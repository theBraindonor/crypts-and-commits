---
archived: false
boss: b025-observe-wanderer-runs
created_by: John Hoff
created_on: '2026-12-22T15:28:03Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: the batching gap was fixed directly in the mutation-testing
    definition (each check is its own command). The permission entries, untested outside
    auto mode, are promoted to b025 as something its runs watch for.'
  'on': '2026-12-22T15:50:36Z'
name: r026-mutation-wanderer-batched-checks-and-permissions
origin: c019/e003 verification of travel mutation-testing-20261222T064617Z, 2026-12-22
resolution: 'Planning 2026-12-22: the batching gap was fixed directly in the mutation-testing
  definition (each check is its own command). The permission entries, untested outside
  auto mode, are promoted to b025 as something its runs watch for.'
status: promoted
summary: The mutation-testing wanderer's first run put many checks in one shell command,
  so a hanging mutant could have cut off a batch before the script's time limit applied.
  The definition should require one command per check. The shared permission entries
  are also untested outside auto mode.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:36Z'
---

# Mutation wanderer: batched checks and untested permissions

Two workflow gaps found while verifying the first `mutation-testing` run (PR #49). Neither casts doubt on its findings.

## Checks were batched

The run put 20 module checks in one shell command and seven full checks in each of two others, each with a 600000 ms limit. Each full batch took about 7 minutes. The script allows 120 seconds for a module check and 300 seconds for each part of a full one, so one or two hanging mutants could have pushed a batch past the command limit. The batch would then be cut off before the script reported `timeout`, losing results and possibly leaving test processes and a temporary directory behind.

The definition says the script's own time limits must apply first and that the run must wait for each check to report before continuing. It does not say outright that each check needs its own command, and it does not say whether a shell loop around the script counts as "another script". The run also requested its first progress entry while a batch was running. The entry was saved only when the batch ended, which made the travel's timestamps look inconsistent with its claim that the checks ran one at a time.

Possible change: say that each check runs as its own command, with no loops or wrapper functions, and that travel entries are written between checks.

## The permission entries are untested outside auto mode

The developer saw no permission prompts, but the session ran in auto mode, where an automated check can approve commands. The batches were multi-line shell scripts that probably do not match `Bash(uv run python packages/crypts-and-commits/tools/mutant_check.py *)`. So the run does not show that the shared entries are enough by themselves, including for multi-line replacement text.

Possible check: a later run outside auto mode with one command per check.
