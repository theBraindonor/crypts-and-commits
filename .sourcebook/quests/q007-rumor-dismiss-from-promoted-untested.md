---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:19Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:40Z'
name: q007-rumor-dismiss-from-promoted-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: No test checks that a promoted rumor cannot be dismissed directly. Allowing
  it passes the full suite, yet would write a dismissed rumor that still names a boss,
  which the module then refuses to load.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:40Z'
wanderer: mutation-testing
---

# Dismissing a promoted rumor is untested

Module: `cac.core.rumor`. Function: `dismiss`.

## Mutant

- Original: `("open",), "dismissed"`
- Replacement: `("open", "promoted"), "dismissed"`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

Only open rumors may be dismissed; a promoted one must be reopened first. If `dismiss` accepted a promoted rumor, it would set `status: dismissed` and leave `boss` in place, since only `reopen` clears it. From reading the code, `_load` rejects that combination, so the rumor could no longer be read, reopened or archived through the tools.

## Check a new test should make

Promote a rumor, then assert that `dismiss` raises `RumorError` and leaves the file's bytes unchanged.
