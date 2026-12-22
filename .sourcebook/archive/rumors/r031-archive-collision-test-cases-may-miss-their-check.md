---
archived: true
boss: null
created_by: John Hoff
created_on: '2026-12-22T20:28:07Z'
history:
- action: dismiss
  by: John Hoff
  message: 'Planning 2026-12-22: dismissed. Reading the code supports the observation:
    a campaign or boss that is both live and archived is rejected before _archive_paths
    checks for collisions. But every case already refuses the archive and changes
    nothing, so no behavior is at risk. Not checked by running a mutation.'
  'on': '2026-12-22T20:38:46Z'
name: r031-archive-collision-test-cases-may-miss-their-check
origin: Noticed by the unit-test-smells wanderer (travel unit-test-smells-20261222T195340Z),
  captured in c021/e004, 2026-12-22
resolution: 'Planning 2026-12-22: dismissed. Reading the code supports the observation:
  a campaign or boss that is both live and archived is rejected before _archive_paths
  checks for collisions. But every case already refuses the archive and changes nothing,
  so no behavior is at risk. Not checked by running a mutation.'
status: dismissed
summary: 'Unverified: in `test_archive_collision_preserves_every_record`, the campaign
  and boss cases may be rejected by earlier checks for a record that exists both live
  and archived. If so, only the encounter case reaches the collision check in `_archive_paths`
  that the test seems to target.'
updated_by: John Hoff
updated_on: '2026-12-22T20:38:53Z'
---

# Archive collision test cases may miss their check

## Observation

`test_archive_collision_preserves_every_record` in `packages/crypts-and-commits/tests/core/test_coupling.py` places a file at the archive destination of a campaign, a boss or an encounter. It then expects archiving the campaign to raise `LinkError` and change nothing.

The wanderer's log says that the campaign and boss cases are rejected by earlier checks for a record that is both live and archived, so only the encounter case reaches the collision check in `_archive_paths` (`src/cac/core/coupling.py`).

This was read, not run. The test may still be right in what it promises, since every case does refuse and preserve the records. The question is whether the collision check itself is protected for campaigns and bosses, or whether those two parts of it can never be reached.

## Suggested handling

Loosen the check for campaigns and bosses only, and run `mutant_check.py` on the `coupling` module. If the change survives, decide whether the earlier checks make those parts unnecessary or whether the test should check the error message, so that each case shows which check refused it.
