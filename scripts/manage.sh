#!/usr/bin/env bash
# Bash 3.2+, macOS or Linux. All paths refer to the current user.
set -euo pipefail
umask 077
die() { printf '%s\n' "$*" >&2; exit 1; }
base=$(cd "$(dirname "$0")/.." && pwd -P)
root=${AET_HOME:-"$HOME/.agents"}
dest=$root/skills
state=$root/.aet
action=${1:-status}
shift || true
case "$action" in
    install|update|preview|status|validate|backup|remove) ;;
    restore|recover) id=${1:-}; shift || true; [[ $id =~ ^[0-9]+(-[0-9]+)+$ ]] || die 'Supply backup ID';;
    *) die 'Use install, update, preview, status, validate, backup, restore ID, recover ID or remove, then skill names';;
esac
[[ $root == /* && $root != / ]] || die 'Use an absolute, non-root AET_HOME'
safe() { [[ ! -L "$1" ]] || die "Refusing symbolic link $1"; }
for p in "$root" "$dest" "$state" "$state/current" "$state/backups" "$base/skills" "$base/local"; do safe "$p"; done
if [[ $action == restore || $action == recover ]]; then
    safe "$state/backups/$id"
    [[ -d "$state/backups/$id" ]] || die 'Unknown backup'
fi
[[ $action != recover || $# -gt 0 ]] || die 'Supply explicit skill names for recovery'
tmp=$(mktemp -d)
locked=0
cleanup() {
    rm -rf "$tmp"
    if [[ $locked == 1 ]]; then rmdir "$state/lock"; fi
}
trap cleanup EXIT
case "$action" in
    status|preview|validate) ;;
    *)
        mkdir -p "$state"
        mkdir "$state/lock" || die 'Another operation or stale lock'
        locked=1
        ;;
esac
catalog=$base/scripts/catalog.txt
validate_skill() {
    local file=$1 name=$2
    safe "$file"
    [[ -f $file ]] || die "Missing $name"
    # Validate RFC 3629 byte ranges using numeric input, independent of locale.
    LC_ALL=C od -A n -v -t u1 "$file" | LC_ALL=C awk '
        {
            for (i = 1; i <= NF; i++) {
                byte = $i + 0
                if (remaining) {
                    if (byte < low || byte > high) { invalid = 1; exit }
                    remaining--
                    low = 128
                    high = 191
                } else if (byte >= 128) {
                    low = 128
                    high = 191
                    if (byte >= 194 && byte <= 223) {
                        remaining = 1
                    } else if (byte >= 224 && byte <= 239) {
                        remaining = 2
                        if (byte == 224) low = 160
                        if (byte == 237) high = 159
                    } else if (byte >= 240 && byte <= 244) {
                        remaining = 3
                        if (byte == 240) low = 144
                        if (byte == 244) high = 143
                    } else { invalid = 1; exit }
                }
            }
        }
        END { exit (invalid || remaining) }
    ' || die "Invalid UTF-8: $name"
    LC_ALL=C tr -d '\000' < "$file" | cmp -s "$file" - || die "Malformed $name"
    [[ $(tail -c 1 "$file") != $'\r' ]] || die "Malformed $name"
    LC_ALL=C awk -v name="$name" '
        # Unicode whitespace encoded as UTF-8, independent of the installed locale.
        function nonblank(s) {
            gsub(/[[:space:]]|\302\205|\302\240|\341\232\200|\342\200[\200-\212\250\251\257]|\342\201\237|\343\200\200/, "", s)
            return length(s) > 0
        }
        { sub(/\r$/, ""); if (index($0, "\r")) invalid = 1 }
        NR == 1 { if ($0 != "---") invalid = 1 }
        NR == 2 { if ($0 != "name: " name) invalid = 1 }
        NR == 3 {
            if ($0 !~ /^description: "[^"\\[:cntrl:]]+"$/ || $0 ~ /\302[\200-\237]|\342\200[\250\251]/ ||
                !nonblank(substr($0, 15, length($0) - 15))) invalid = 1
        }
        NR == 4 { if ($0 != "---") invalid = 1 }
        NR > 4 { if (nonblank($0)) body = 1 }
        END { exit (invalid || !body) }
    ' "$file" || die "Malformed $name"
}
if [[ $action == restore || $action == recover ]]; then
    (
        [[ -r "$state/backups/$id" && -x "$state/backups/$id" ]] || die 'Unreadable backup'
        shopt -s dotglob nullglob
        for entry in "$state/backups/$id"/*; do
            n=${entry##*/}
            [[ $n =~ ^[a-z][a-z0-9-]*\.md$ ]] && grep -Fxq "${n%.md}" "$catalog" || die 'Unexpected backup entry'
            validate_skill "$entry" "${n%.md}"
        done
    )
fi
if [[ $# == 0 ]]; then
    while IFS= read -r n; do
        if [[ $action != restore || -f "$state/backups/$id/$n.md" ]]; then set -- "$@" "$n"; fi
    done < "$catalog"
fi
[[ $# -gt 0 ]] || die 'No matching skills'
conflicts=0
for n in "$@"; do
    [[ $n =~ ^[a-z][a-z0-9-]*$ ]] && grep -Fxq "$n" "$catalog" || die "Unknown skill $n"
    [[ ! -e "$tmp/$n.md" ]] || die 'Duplicate selection'
    folder=$dest/$n
    current=$state/current/$n.md
    live=$folder/SKILL.md
    src=$base/skills/$n/SKILL.md
    extra=$base/local/$n.md
    for p in "$folder" "$live" "$current" "$base/skills/$n" "$src" "$extra"; do safe "$p"; done
    if [[ $action == restore || $action == recover ]]; then src=$state/backups/$id/$n.md; safe "$src"; fi
    validate_skill "$src" "$n"
    cp "$src" "$tmp/$n.md"
    if [[ $action != restore && $action != recover && -f $extra ]]; then
        printf '\n## Local preferences\n\n' >> "$tmp/$n.md"
        cat "$extra" >> "$tmp/$n.md"
        validate_skill "$tmp/$n.md" "$n"
    fi
    if [[ $action == validate ]]; then echo "valid $n"; continue; fi
    if [[ $action == recover ]]; then
        [[ -f $live ]] && cmp -s "$live" "$src" || die "Recovery conflict $n"
        entries=$(find "$folder" -mindepth 1 -maxdepth 1 ! -name SKILL.md -print) || die "Unreadable skill $n"
        [[ -z $entries ]] || die "Recovery conflict $n"
        if [[ -e $current ]]; then
            [[ -f $current ]] && cmp -s "$current" "$src" || die "Recovery conflict $n"
            echo "current $n"
        else
            echo "recoverable $n"
            echo "$n" >> "$tmp/plan"
        fi
        continue
    fi
    if [[ ! -e $folder && ! -e $current ]]; then
        result=absent
    elif [[ ! -f $current || ! -f $live ]] || ! cmp -s "$live" "$current"; then
        result=conflict
    elif ! entries=$(find "$folder" -mindepth 1 -maxdepth 1 ! -name SKILL.md -print) || [[ -n $entries ]]; then
        result=conflict
    elif cmp -s "$live" "$tmp/$n.md"; then
        result=current
    else
        result=changed
    fi
    echo "$result $n"
    if [[ $result == conflict ]]; then conflicts=1; fi
    case "$action:$result" in
        install:absent|install:changed|update:changed|restore:absent|restore:changed|backup:current|backup:changed|remove:current|remove:changed) echo "$n" >> "$tmp/plan";;
    esac
done
[[ $conflicts == 0 ]] || die 'Conflict: preserve local data and resolve before retrying'
[[ -s $tmp/plan ]] || exit 0
mkdir -p "$dest" "$state/current" "$state/backups"
if [[ $action == recover ]]; then
    while IFS= read -r n; do
        current=$state/current/$n.md
        staged=$(mktemp "$current.XXXXXXXX")
        cat "$tmp/$n.md" > "$staged"
        mv -f "$staged" "$current"
        echo "recover $n"
    done < "$tmp/plan"
    exit 0
fi
backup=$state/backups/$(date -u +%Y%m%d%H%M%S)-$$-$RANDOM
while IFS= read -r n; do
    if [[ -f $dest/$n/SKILL.md ]]; then
        if [[ ! -d $backup ]]; then mkdir "$backup"; echo "Backup: ${backup##*/}"; fi
        cp "$dest/$n/SKILL.md" "$backup/$n.md"
    fi
done < "$tmp/plan"
[[ $action != backup ]] || exit 0
while IFS= read -r n; do
    folder=$dest/$n
    current=$state/current/$n.md
    if [[ $action == remove ]]; then
        rm "$folder/SKILL.md"
        rmdir "$folder"
        rm "$current"
    else
        mkdir -p "$folder"
        for target in "$folder/SKILL.md" "$current"; do
            staged=$(mktemp "$target.XXXXXXXX")
            cat "$tmp/$n.md" > "$staged"
            mv -f "$staged" "$target"
        done
    fi
    echo "$action $n"
done < "$tmp/plan"
