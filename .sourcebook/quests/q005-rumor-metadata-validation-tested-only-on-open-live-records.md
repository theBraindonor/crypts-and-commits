---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:18Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:38Z'
name: q005-rumor-metadata-validation-tested-only-on-open-live-records
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: The rumor inconsistent-metadata test damages only an open live record, so
  _load can stop rejecting an archived record flagged unarchived, or a promoted rumor
  with a missing or empty boss, without any test failing.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:38Z'
wanderer: mutation-testing
---

# Rumor metadata validation is tested only on open live records

Module: `cac.core.rumor`. Function: `_load`. `test_inconsistent_metadata_is_rejected` starts every case from an open, live rumor, so checks that matter for archived or promoted rumors are not exercised.

## Mutants

1. Archive flag/location mismatch, one direction only
   - Original: `post.get("archived", False) != archived:`
   - Replacement: `(post.get("archived", False) and not archived):`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).
2. Promoted without a boss
   - Original: `(post["status"] == "promoted") != isinstance(linked, str)`
   - Replacement: `(post["status"] != "promoted" and isinstance(linked, str))`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).
3. Promoted with an empty boss
   - Original: ` or (linked is not None and not linked)` (with its leading space)
   - Replacement: empty text
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

- A record in the archive directory with `archived: false` would load. Because `_editable` trusts that flag, the archived record could then be edited or reopened.
- A promoted rumor whose `boss` is missing or empty would load as valid, although it links to no goal.

## Check a new test should make

Extend the damage cases with other starting states, each expecting `RumorError` from `read_metadata`: an archived rumor with `archived` set to `False`; a promoted rumor with `boss` set to `None`; and a promoted rumor with `boss` set to an empty string.
