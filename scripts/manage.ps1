#Requires -Version 7.0
param(
    [ValidateSet('install','update','preview','status','backup','restore','remove','validate')]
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
function Write-AtomicText([string]$Path, [string]$Content) {
    $stage = $Path + '.' + [guid]::NewGuid().ToString('N')
    [IO.File]::WriteAllText($stage, $Content)
    [IO.File]::Move($stage, $Path, $true)
}
foreach ($p in @($root,$dest,$state,"$state/current","$state/backups","$base/skills","$base/local")) { Assert-RegularPath $p }
if ($Action -eq 'restore') {
    $id = $Names[0]
    if ($id -notmatch '^[0-9][0-9-]*$') { throw 'Supply backup ID' }
    $source = "$state/backups/$id"
    Assert-RegularPath $source
    if (![IO.Directory]::Exists($source)) { throw 'Unknown backup' }
    $Names = @($Names | Select-Object -Skip 1)
    if (!$Names) { $Names = @($catalog | Where-Object { [IO.File]::Exists("$source/$_.md") }) }
} elseif (!$Names) { $Names = $catalog }
if (!$Names) { throw 'No matching skills' }
$locked = $false
try {
    if ($Action -notin @('preview','status','validate')) {
        [void][IO.Directory]::CreateDirectory($state)
        [void](New-Item -ItemType Directory -Path "$state/lock")
        $locked = $true
        foreach ($p in @($dest,"$state/current","$state/backups")) { [void][IO.Directory]::CreateDirectory($p) }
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
        $src = if ($Action -eq 'restore') { "$source/$n.md" } else { "$base/skills/$n/SKILL.md" }
        foreach ($p in @($folder,$live,$current,$extra,"$base/skills/$n",$src)) { Assert-RegularPath $p }
        $content = [IO.File]::ReadAllText($src)
        if ($content -cnotmatch "(?m)^name: $n\r?$" -or $content -notmatch '(?m)^description: .') { throw "Malformed $n" }
        if ($Action -ne 'restore' -and [IO.File]::Exists($extra)) { $content += "`n## Local preferences`n`n" + [IO.File]::ReadAllText($extra) }
        if ($Action -eq 'validate') { Write-Output "valid $n"; continue }
        if (!(Test-Path -LiteralPath $folder) -and !(Test-Path -LiteralPath $current)) {
            $result = 'absent'
        } elseif (![IO.File]::Exists($current) -or ![IO.File]::Exists($live) -or @([IO.Directory]::GetFileSystemEntries($folder)).Count -ne 1 -or (Get-FileHash -LiteralPath $live).Hash -ne (Get-FileHash -LiteralPath $current).Hash) {
            $result = 'conflict'
            $conflicts = $true
        } elseif ([IO.File]::ReadAllText($live).Equals($content)) {
            $result = 'current'
        } else {
            $result = 'changed'
        }
        Write-Output "$result $n"
        if (($Action -in @('backup','remove') -and $result -ne 'absent') -or ($Action -in @('install','restore') -and $result -ne 'current') -or ($Action -eq 'update' -and $result -eq 'changed')) { $plan[$n] = $content }
    }
    if ($conflicts) { throw 'Conflict: preserve local data and resolve before retrying' }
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
            Write-AtomicText "$folder/SKILL.md" $plan[$n]
            Write-AtomicText $current $plan[$n]
        }
        Write-Output "$Action $n"
    }
} finally {
    if ($locked) { [IO.Directory]::Delete("$state/lock") }
}
