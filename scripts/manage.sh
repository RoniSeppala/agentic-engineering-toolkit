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
    restore) id=${1:-}; shift || true; [[ $id =~ ^[0-9-]+$ && $id == *[0-9]* ]] || die 'Supply backup ID';;
    *) die 'Use install, update, preview, status, validate, backup, restore ID or remove, then optional skill names';;
esac
[[ $root == /* && $root != / ]] || die 'Use an absolute, non-root AET_HOME'
safe() { [[ ! -L "$1" ]] || die "Refusing symbolic link $1"; }
for p in "$root" "$dest" "$state" "$state/current" "$state/backups" "$base/skills" "$base/local"; do safe "$p"; done
if [[ $action == restore ]]; then
    safe "$state/backups/$id"
    [[ -d "$state/backups/$id" ]] || die 'Unknown backup'
fi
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
        mkdir -p "$dest" "$state/current" "$state/backups";;
esac
catalog=$base/scripts/catalog.txt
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
    if [[ $action == restore ]]; then src=$state/backups/$id/$n.md; safe "$src"; fi
    [[ -f $src ]] && grep -Fxq "name: $n" "$src" && grep -q '^description: .' "$src" || die "Missing or malformed $n"
    cp "$src" "$tmp/$n.md"
    if [[ $action != restore && -f $extra ]]; then
        printf '\n## Local preferences\n\n' >> "$tmp/$n.md"
        cat "$extra" >> "$tmp/$n.md"
    fi
    if [[ $action == validate ]]; then echo "valid $n"; continue; fi
    if [[ ! -e $folder && ! -e $current ]]; then
        result=absent
    elif [[ ! -f $current || ! -f $live ]] || ! cmp -s "$live" "$current"; then
        result=conflict
    elif [[ -n $(find "$folder" -mindepth 1 -maxdepth 1 ! -name SKILL.md -print) ]]; then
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
