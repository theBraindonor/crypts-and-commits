---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-22T07:03:46Z'
history: []
name: q011-rumor-get-summary-duplication-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: null
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: open
summary: 'No test checks that the rumor_get result carries the summary only at the
  top level: leaving a second copy inside metadata passes the full suite.'
updated_by: John Hoff
updated_on: '2026-12-22T07:03:46Z'
wanderer: mutation-testing
---

# The shape of the rumor get result is untested

Module: `cac.core.rumor`. Function: `get_payload` (shared by the `rumor_get` MCP tool and `cac rumor get`).

## Mutant

- Original: `metadata.pop("summary", "")`
- Replacement: `metadata.get("summary", "")`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

The summary, up to 500 characters, would be returned twice: at the top level and again inside `metadata`. That changes the result agents read and uses up part of the response budget.

## Check a new test should make

Assert that `get_payload` returns the summary at the top level and that `"summary"` is not a key of its `metadata`.
