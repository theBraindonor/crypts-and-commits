---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:50Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:44Z'
name: q012-rumor-archive-inclusive-list-order-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: No test lists live and archived rumors together in an order that needs merging,
  so list_rumors could return all live names before all archived ones without any
  test failing.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:44Z'
wanderer: mutation-testing
---

# Order of archive-inclusive rumor lists is untested

Module: `cac.core.rumor`. Function: `list_rumors`.

## Mutant

- Original: `sorted(live + archived)`
- Replacement: `live + archived`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

`rumor_list(include_archived=True)` would show every live name first and the archived names after them, instead of one list in name order. The last entry would no longer be the highest-numbered rumor, which is easy to misread when choosing the next number.

## Check a new test should make

Create `r001`, `r002` and `r003`, dismiss and archive `r001`, and assert that `list_rumors(include_archived=True)` returns the three names in numeric order.
