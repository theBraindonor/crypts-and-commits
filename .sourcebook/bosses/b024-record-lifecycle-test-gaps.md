---
archived: false
campaign: c020-release-readiness-and-test-gaps
created_by: John Hoff
created_on: '2026-12-22T15:50:10Z'
depends_on: []
name: b024-record-lifecycle-test-gaps
status: vanquished
summary: 'Close the record lifecycle test gaps found by the first mutation-testing
  run (q004-q012): add the missing `rumor` tests, and the same tests for `quest` and
  `ruling` where they apply and are not already covered. Done when the 14 reported
  mutants and their quest and ruling equivalents are killed through mutant_check.py.
  No source changes are expected unless a test exposes a real bug.'
updated_by: John Hoff
updated_on: '2026-12-22T17:56:47Z'
---

# b024 Close record lifecycle test gaps

## Goal

Protect the behavior that the first mutation-testing run showed to be untested in `cac.core.rumor`, and close the same gaps in its sibling modules `quest` and `ruling`.

## Rationale

The run (travel `mutation-testing-20261222T064617Z`) confirmed 14 surviving mutants against the full `crypts-and-commits` suite and grouped them into nine quests, q004 to q012. Several would damage records or hide problems: a live/archive name conflict silently resolved, invalid metadata accepted, a dismissed rumor that still names a boss, stale updated stamps, or a failed archival leaving two copies.

`quest` and `ruling` share most of this code. A planning comparison by test name and text search (2026-12-22, not a mutation run) suggests that many of the same gaps exist there. Some are already covered, such as the `quest` summary shape and the `ruling` live/archive overlap in lists. `ruling` has no promotion or renumbering, so those gaps do not apply to it.

## Scope

- Add the tests q004 to q012 describe for `rumor`. Each quest gives the exact mutants and the check to make.
- For `quest` and `ruling`, confirm which equivalent gaps exist and add the missing tests.
- Change source only if a new test exposes a real bug.

Out of scope: other modules, a mutation score, and refactoring the shared code of the three modules.

## Success conditions

- Each of the 14 reported mutants is killed when re-run through `mutant_check.py`.
- Each equivalent `quest` and `ruling` mutant that applies is killed as well, and those that do not apply are listed with the reason.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level.
