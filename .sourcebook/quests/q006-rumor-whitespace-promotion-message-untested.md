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
  'on': '2026-12-22T15:50:39Z'
name: q006-rumor-whitespace-promotion-message-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: No test promotes a rumor with a whitespace-only message, so promote could
  store blank text as the resolution and history message instead of None without any
  test failing.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:39Z'
wanderer: mutation-testing
---

# Whitespace-only promotion messages are untested

Module: `cac.core.rumor`. Function: `promote`.

## Mutant

- Original: `message if message and message.strip() else None`
- Replacement: `message if message else None`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

Promoting with a message such as two spaces would write that blank text to the rumor's `resolution` and to its `history` entry, instead of `None`. `test_promote_links_only_the_rumor_and_accepts_short_boss_refs` covers `None`, an empty string and real text, but not whitespace.

## Check a new test should make

Promote with a whitespace-only message and assert that `resolution` and the new history entry's `message` are both `None`.
