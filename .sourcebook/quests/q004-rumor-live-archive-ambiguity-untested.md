---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:17Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:37Z'
name: q004-rumor-live-archive-ambiguity-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: 'No test covers a rumor name that exists both live and archived: removing
  the ambiguity guard in rumor_path or the overlap guard in list_rumors passes the
  full suite.'
updated_by: John Hoff
updated_on: '2026-12-22T15:50:37Z'
wanderer: mutation-testing
---

# Rumor live/archive ambiguity is untested

Module: `cac.core.rumor`. Functions: `rumor_path` and `list_rumors`.

## Mutants

1. `rumor_path`
   - Original: `if live.exists() and archived.exists():`
   - Replacement: `if False:`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).
2. `list_rumors`
   - Original: `    if overlap:`
   - Replacement: `    if False:`
   - Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

When the same rumor name is present both live and archived (for example after a branch merge), `rumor_path` would silently pick the live record instead of refusing. `list_rumors` would no longer refuse the overlap, and with archives included would list the name twice.

## Check a new test should make

Create, dismiss and archive a rumor, then put a live copy with the same name beside the archived one. Assert that `rumor_path` (or `read_metadata`) and `list_rumors`, with and without `include_archived`, each raise `RumorError`. Check the two functions separately, because either guard can be lost alone.
