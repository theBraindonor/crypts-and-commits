---
archived: false
boss: b033-campaign-membership-and-schema-check-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:08:31Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-23T04:16:25Z'
name: q031-campaign-boss-stored-order-on-read-untested
origin: mutation-testing wanderer run mutation-testing-20261223T035030Z at 3277d4d
resolution: null
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
run_log: mutation-testing-20261223T035030Z
status: promoted
summary: No test reads a campaign whose stored bosses list is out of order, so reading
  could return the stored order unchanged without any test failing, and re-selecting
  the same bosses would then be recorded as a change.
updated_by: John Hoff
updated_on: '2026-12-23T04:16:25Z'
wanderer: mutation-testing
---

# Reading an out-of-order stored bosses list is untested

Module: `cac.core.campaign_bosses`. Function: `read`.

## Mutant

- Original: `return validate(metadata["bosses"])`
- Replacement: `return validate(metadata["bosses"]) and metadata["bosses"]`
- Module tests: survived (71 passed). Full suite: survived (2196 passed).

The replacement still validates the stored list, but returns it in its stored order instead of the canonical one.

## What would break unnoticed

`cac` always stores the list in order, so this needs a record whose list was reordered some other way, such as while resolving a Git merge. For such a record:

- `campaign_get` and prime would show the bosses out of order.
- From reading the code, `coupling.set_bosses` compares the sorted request with the list it read. Selecting the same bosses again on a draft would therefore no longer be a no-op: it would rewrite the campaign and add a "Bosses changed" log entry although nothing changed.

## Check a new test should make

Create a draft campaign with `b001` and `b002`, rewrite its stored `bosses` as `["b002-goal", "b001-goal"]`, and assert that:

1. `campaign.read_campaign` returns `["b001-goal", "b002-goal"]`;
2. `campaign.set_bosses` with the same two bosses leaves every file unchanged.

This suggestion comes from reading the code and was not run.
