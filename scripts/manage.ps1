#Requires -Version 7.0
param(
    [ValidateSet('install','update','preview','status','backup','restore','recover','remove','validate')]
    [string]$Action = 'status',
    [Parameter(ValueFromRemainingArguments)]
    [string[]]$Names
)
$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $PSScriptRoot
$root = if ($env:AET_HOME) { $env:AET_HOME } else { Join-Path $HOME '.agents' }
if (![IO.Path]::IsPathFullyQualified($root) -or [IO.Path]::GetFullPath($root) -eq [IO.Path]::GetPathRoot($root)) { throw 'Use an absolute non-root AET_HOME' }
$dest = Join-Path $root 'skills'
$state = Join-Path $root '.aet'
$catalog = Get-Content -LiteralPath "$base/scripts/catalog.txt"
function Assert-RegularPath([string]$Path) {
    $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
    if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw "Refusing link $Path" }
}
function Write-AtomicBytes([string]$Path, [byte[]]$Content) {
    $stage = $Path + '.' + [guid]::NewGuid().ToString('N')
    try {
        [IO.File]::WriteAllBytes($stage, $Content)
        [IO.File]::Move($stage, $Path, $true)
    } finally { [IO.File]::Delete($stage) }
}
$utf8 = [Text.UTF8Encoding]::new($false, $true)
function Assert-Skill([string]$Path, [string]$Name) {
    Assert-RegularPath $Path
    if (![IO.File]::Exists($Path)) { throw "Missing $Name" }
    Assert-SkillContent ([IO.File]::ReadAllBytes($Path)) $Name
}
function Assert-SkillContent([byte[]]$Bytes, [string]$Name) {
    $raw = $utf8.GetString($Bytes).Replace("`r`n", "`n")
    $match = [regex]::Match($raw, '\A---\nname: ([a-z][a-z0-9-]*)\ndescription: "([^"\\\x00-\x1f\x7f-\x9f\u2028\u2029]+)"\n---\n([\s\S]*)\z')
    if (!$match.Success -or $match.Groups[1].Value -cne $Name -or
        [string]::IsNullOrWhiteSpace($match.Groups[2].Value) -or
        [string]::IsNullOrWhiteSpace($match.Groups[3].Value) -or
        $raw.Contains("`r") -or $raw.Contains([char]0)) { throw "Malformed $Name" }
}
function Test-SameFile([string]$First, [string]$Second) {
    return [IO.File]::Exists($First) -and [IO.File]::Exists($Second) -and
        (Get-FileHash -LiteralPath $First).Hash -eq (Get-FileHash -LiteralPath $Second).Hash
}
function Get-ContentHash([byte[]]$Content) {
    $stream = [IO.MemoryStream]::new($Content)
    try { (Get-FileHash -InputStream $stream).Hash }
    finally { $stream.Dispose() }
}
foreach ($p in @($root,$dest,$state,"$state/current","$state/backups","$base/skills","$base/local")) { Assert-RegularPath $p }
if ($Action -in @('restore','recover')) {
    $id = $Names[0]
    if ($id -notmatch '\A[0-9]+(?:-[0-9]+)+\z') { throw 'Supply backup ID' }
    $source = "$state/backups/$id"
    Assert-RegularPath $source
    if (![IO.Directory]::Exists($source)) { throw 'Unknown backup' }
    $Names = @($Names | Select-Object -Skip 1)
    if ($Action -eq 'recover' -and $Names.Count -eq 0) { throw 'Supply explicit skill names for recovery' }
    if ($Names.Count -eq 0) { $Names = @($catalog | Where-Object { [IO.File]::Exists("$source/$_.md") }) }
} elseif ($Names.Count -eq 0) { $Names = $catalog }
if ($Names.Count -eq 0) { throw 'No matching skills' }
$locked = $false
try {
    if ($Action -notin @('preview','status','validate')) {
        [void][IO.Directory]::CreateDirectory($state)
        [void](New-Item -ItemType Directory -Path "$state/lock")
        $locked = $true
    }
    if ($Action -in @('restore','recover')) {
        foreach ($entry in Get-ChildItem -LiteralPath $source -Force) {
            if ($entry.Name -cnotmatch '\A([a-z][a-z0-9-]*)\.md\z' -or $Matches[1] -cnotin $catalog) { throw 'Unexpected backup entry' }
            Assert-Skill $entry.FullName $Matches[1]
        }
    }
    $plan = @{}
    $seen = @{}
    $conflicts = $false
    foreach ($n in $Names) {
        if ($n -cnotmatch '^[a-z][a-z0-9-]*$' -or $n -cnotin $catalog -or $seen.ContainsKey($n)) { throw "Unknown or duplicate skill $n" }
        $seen[$n] = $true
        $folder = "$dest/$n"
        $live = "$folder/SKILL.md"
        $current = "$state/current/$n.md"
        $extra = "$base/local/$n.md"
        $src = if ($Action -in @('restore','recover')) { "$source/$n.md" } else { "$base/skills/$n/SKILL.md" }
        foreach ($p in @($folder,$live,$current,$extra,"$base/skills/$n",$src)) { Assert-RegularPath $p }
        Assert-Skill $src $n
        $content = [IO.File]::ReadAllBytes($src)
        if ($Action -notin @('restore','recover') -and [IO.File]::Exists($extra)) {
            $content += $utf8.GetBytes("`n## Local preferences`n`n") + [IO.File]::ReadAllBytes($extra)
            Assert-SkillContent $content $n
        }
        if ($Action -eq 'validate') { Write-Output "valid $n"; continue }
        if ($Action -eq 'recover') {
            if (!(Test-SameFile $live $src) -or @([IO.Directory]::GetFileSystemEntries($folder)).Count -ne 1 -or
                ((Test-Path -LiteralPath $current) -and !(Test-SameFile $current $src))) { throw "Recovery conflict $n" }
            if ([IO.File]::Exists($current)) { Write-Output "current $n" }
            else { Write-Output "recoverable $n"; $plan[$n] = $content }
            continue
        }
        if (!(Test-Path -LiteralPath $folder) -and !(Test-Path -LiteralPath $current)) {
            $result = 'absent'
        } elseif (![IO.File]::Exists($current) -or ![IO.File]::Exists($live) -or @([IO.Directory]::GetFileSystemEntries($folder)).Count -ne 1 -or (Get-FileHash -LiteralPath $live).Hash -ne (Get-FileHash -LiteralPath $current).Hash) {
            $result = 'conflict'
            $conflicts = $true
        } elseif ((Get-ContentHash $content) -eq (Get-FileHash -LiteralPath $live).Hash) {
            $result = 'current'
        } else {
            $result = 'changed'
        }
        Write-Output "$result $n"
        if (($Action -in @('backup','remove') -and $result -ne 'absent') -or ($Action -in @('install','restore') -and $result -ne 'current') -or ($Action -eq 'update' -and $result -eq 'changed')) { $plan[$n] = $content }
    }
    if ($conflicts) { throw 'Conflict: preserve local data and resolve before retrying' }
    if (!$plan.Count) { return }
    foreach ($p in @($dest,"$state/current","$state/backups")) { [void][IO.Directory]::CreateDirectory($p) }
    if ($Action -eq 'recover') {
        foreach ($n in $plan.Keys) {
            Write-AtomicBytes "$state/current/$n.md" $plan[$n]
            Write-Output "recover $n"
        }
        return
    }
    $backupId = [DateTime]::UtcNow.ToString('yyyyMMddHHmmssfffffff') + "-$PID"
    $backup = "$state/backups/$backupId"
    foreach ($n in $plan.Keys) {
        $live = "$dest/$n/SKILL.md"
        if ([IO.File]::Exists($live)) {
            if (![IO.Directory]::Exists($backup)) {
                [void][IO.Directory]::CreateDirectory($backup)
                Write-Output "Backup: $backupId"
            }
            [IO.File]::Copy($live, "$backup/$n.md")
        }
    }
    if ($Action -eq 'backup') { return }
    foreach ($n in $plan.Keys) {
        $folder = "$dest/$n"
        $current = "$state/current/$n.md"
        if ($Action -eq 'remove') {
            [IO.File]::Delete("$folder/SKILL.md")
            [IO.Directory]::Delete($folder)
            [IO.File]::Delete($current)
        } else {
            [void][IO.Directory]::CreateDirectory($folder)
            Write-AtomicBytes "$folder/SKILL.md" $plan[$n]
            Write-AtomicBytes $current $plan[$n]
        }
        Write-Output "$Action $n"
    }
} finally {
    if ($locked) { [IO.Directory]::Delete("$state/lock") }
}
