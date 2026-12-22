---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:39Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:42Z'
name: q009-rumor-archive-failure-recovery-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: No test makes archive_rumor fail partway. Dropping the archive destination
  from its Recovery scope passes the full suite, yet a failed archive could then leave
  both a live and an archived copy.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:42Z'
wanderer: mutation-testing
---

# Recovery from a failed rumor archival is untested

Module: `cac.core.rumor`. Function: `archive_rumor`.

## Mutant

- Original: `Recovery(root, [path, destination])`
- Replacement: `Recovery(root, [path])`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

`archive_rumor` writes the archived copy and then removes the live file. If the removal fails, `Recovery` is what deletes the new archived copy again. From reading the code, without `destination` in its scope both copies would remain, and `rumor_path` would then refuse the name as ambiguous. `test_failed_renumber_recovers_files_and_index` covers this kind of failure for `renumber` only.

## Check a new test should make

Mirror the renumber test for archival: with a built index and a dismissed rumor, make removing the live file raise `OSError`. Assert that the live file's bytes are unchanged, no archived file exists, the index is `fresh`, and a search still finds the rumor as unarchived.
