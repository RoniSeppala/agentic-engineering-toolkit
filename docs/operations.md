# Operations and recovery

Use a normal, user-owned source directory separate from the destination. Run PowerShell 7 or Bash from the repository root. Do not mix installer operations concurrently. AET_HOME overrides the entire .agents root for isolated tests. Leave it unset for normal use. Avoid network drives, shared writable directories and linked paths.

## Operations

Substitute the desired catalogue names after the action, separated by spaces. Omission selects the full catalogue. For restore the first argument is the backup ID and omission of names selects only entries in that snapshot.

| Action | Behaviour |
|---|---|
| validate | Check presence and basic metadata of selected source files |
| preview | Show install differences without writing to the destination |
| status | Compare installed, last deployed and desired content |
| install | Add missing selections and refresh changed managed skills |
| update | Refresh existing managed selections only |
| backup | Save selected managed content, printing an ID |
| remove | Back up and delete only unchanged managed selections |
| restore ID | Restore entries from the named backup, preserving replaced versions in a new backup |

Status labels are absent, current, changed and conflict. Changed means the desired content differs from an intact managed copy. A conflict indicates unfamiliar content, local edits, missing state or an extra file. A conflict stops the selected batch before changes. Copy conflicting work somewhere safe, compare it with ~/.agents/.aet/current and reconcile manually. Do not blindly delete an existing skill.

## Examples

```powershell
./scripts/manage.ps1 install home-assistant bluetooth-low-energy
./scripts/manage.ps1 backup
./scripts/manage.ps1 update
./scripts/manage.ps1 remove home-assistant
$BackupId = Read-Host "Backup ID from removal"
./scripts/manage.ps1 restore $BackupId home-assistant
```

```bash
bash scripts/manage.sh install home-assistant bluetooth-low-energy
bash scripts/manage.sh backup
bash scripts/manage.sh update
bash scripts/manage.sh remove home-assistant
read -r backup_id
bash scripts/manage.sh restore "$backup_id" home-assistant
```

Backups are local files in ~/.agents/.aet/backups/ID. A snapshot contains only selected existing files. Restoring one does not remove skills installed later. To undo a fresh installation remove the newly installed names. Do not delete the administrative data while keeping managed skills. Backups have no automatic expiry.

Writes replace individual files by rename. The full batch and its state are not one transaction. If interrupted, inspect the destination, state and backups before retrying. Check for running installers before clearing a stale ~/.agents/.aet/lock directory. Keep an independent copy of valuable edits.

## Optional local preferences

The [templates](../templates) directory contains public examples. To apply one, copy the file to local/ with the same name before preview or update. Only the matching skill receives its snippet, appended at deployment. The documented sizes exclude personal additions. Review snippets as instructions. Never store secrets, real inventory, addresses or private captures there. Content may be sent to a model and appears in local backups.

```powershell
New-Item -ItemType Directory -Force -Path ./local | Out-Null
Copy-Item -LiteralPath ./templates/networking-firewalls.md -Destination ./local/ -Confirm
./scripts/manage.ps1 preview networking-firewalls
./scripts/manage.ps1 update networking-firewalls
```

```bash
mkdir -p local
cp -i templates/networking-firewalls.md local/
bash scripts/manage.sh preview networking-firewalls
bash scripts/manage.sh update networking-firewalls
```

For a new archive, extract separately, review differences and migrate local preferences manually before updating. Keep old source versions for rollback. To use another client, copy the desired SKILL.md files into its documented discovery layout and check support for automatic invocation.
