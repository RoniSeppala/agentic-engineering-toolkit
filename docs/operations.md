# Operations and recovery

Use a normal, user-owned source directory separate from the destination. Run PowerShell 7 or Bash from the repository root. Do not mix installer operations concurrently. AET_HOME overrides the entire .agents root for isolated tests. Leave it unset for normal use. Avoid network drives, shared writable directories and linked paths.

## Operations

Substitute the desired catalogue names after the action, separated by spaces. Omission selects the full catalogue. Restore and recover take a backup ID first. For restore, omission of names selects only entries in that snapshot. Recovery requires explicit names.

| Action | Behaviour |
|---|---|
| validate | Check presence, UTF-8 encoding, restricted frontmatter and non-blank instruction body of selected source files |
| preview | Show install differences without writing to the destination |
| status | Compare installed, last deployed and desired content |
| install | Add missing selections and refresh changed managed skills |
| update | Refresh existing managed selections only |
| backup | Save selected managed content, printing an ID |
| remove | Back up and delete only unchanged managed selections |
| restore ID | Restore entries from the named backup, preserving replaced versions in a new backup |
| recover ID NAME... | Reconstruct missing state for explicitly selected, byte-identical installed skills from a trusted backup |

Status labels are absent, current, changed and conflict. Changed means the desired content differs from an intact managed copy. A conflict indicates unfamiliar content, local edits, missing state or an extra file. A conflict or invalid source stops the selected batch before installed files or current state are changed. See the [metadata format](design.md#supported-metadata). Copy conflicting work somewhere safe, compare it with ~/.agents/.aet/current and reconcile manually. Do not blindly delete an existing skill.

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

## Recover missing administrative state

Use recovery only if you know the installed skill was previously managed by the toolkit and the named backup was created by a trusted installer operation. The backup store is local administrative evidence, without cryptographic authentication. Never use a manually constructed snapshot to adopt an unrelated skill.

1. Stop other installer operations. Preserve a separate copy of the installed content and administrative directory. Run status for the affected skill and identify the missing current state.
2. Locate a trusted backup ID under ~/.agents/.aet/backups. Confirm it contains the exact installed version, including any local preferences and line endings.
3. Explicitly select each affected skill. For example, using an actual backup ID:

   ```powershell
   $BackupId = Read-Host "Trusted backup ID"
   ./scripts/manage.ps1 recover $BackupId networking-firewalls
   ./scripts/manage.ps1 status networking-firewalls
   ```

   ```bash
   read -r backup_id
   bash scripts/manage.sh recover "$backup_id" networking-firewalls
   bash scripts/manage.sh status networking-firewalls
   ```

4. Recovery reports recoverable or current for each selection before writing any state. It creates only missing current files. The installed skill and backup remain byte-identical. Status should report current or changed depending on the desired source and local preferences.

All entries in the named snapshot must be valid catalogue skill files with the supported metadata. Recovery refuses missing files, extra skill-directory contents, links, mismatched content, and conflicting existing state. A missing installation requires ordinary restore. An installed file with genuine local edits requires manual reconciliation. Recovery cannot establish ownership independently of a trusted backup and the owner's knowledge.

If interrupted after writing some state files, check that the installer has stopped and clear its stale lock if present. Inspect any leftover temporary state file alongside the intended current file. Preserve it until its purpose is understood. Retry with the same trusted ID and names. Already reconstructed matching state reports current, and missing matching state is reconstructed. A conflict still stops the entire selected plan.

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
