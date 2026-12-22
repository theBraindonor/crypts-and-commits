---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T06:24:30Z'
encounter: e002-define-mutation-testing-wanderer
history:
- action: canonize
  by: John Hoff
  message: The mutant_check.py entry added to the Commands section of the crypts-and-commits
    region records that the shared settings pre-approve the script for every Claude
    Code session, that it runs replacement text with the developer's own access and
    is not a sandbox, and that every user of it must keep to small logic changes that
    add no file, network, process or environment operations.
  'on': '2026-12-22T15:42:25Z'
name: c019-e002-mutation-script-permission-shared
origin: Developer (John Hoff), response to the first independent review of c019/e002,
  2026-12-22
resolution: The mutant_check.py entry added to the Commands section of the crypts-and-commits
  region records that the shared settings pre-approve the script for every Claude
  Code session, that it runs replacement text with the developer's own access and
  is not a sandbox, and that every user of it must keep to small logic changes that
  add no file, network, process or environment operations.
status: canonized
summary: The mutation script is pre-approved in the project's shared .claude/settings.json,
  although that applies to every Claude Code session in the project and not only to
  wanderer runs.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:37Z'
---

## Decision

Keep the permission for `mutant_check.py` in the shared `.claude/settings.json`.

## Context

The script runs the replacement text it is given as Python, with the developer's own access, and the disposable copy is not a sandbox. The shared settings apply to every Claude Code session in this project, while the rule that mutations stay small logic changes exists only in the wanderer's definition. The alternative was a local settings file inside the wanderer's worktree, which would limit the permission to wanderer runs but need manual setup and not be tracked in Git.

## Consequences

The worktree receives the permission from `main` without extra setup. Other sessions could also run the script without asking.
