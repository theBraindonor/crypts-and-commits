---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:07:02Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps.'
  'on': '2026-12-22T21:50:51Z'
name: q017-region-delete-guard-enabled-wanderers-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: Tests check only that a disabled wanderer blocks deleting its region. Ignoring
  enabled wanderers passes the full suite, yet a region an active wanderer runs in
  could then be deleted.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:51Z'
wanderer: mutation-testing
---

# Region delete guard for enabled wanderers is untested

Module: `cac.core.referrers`. Function: `region_referrers`.

## Mutant

- Original: `if name in (metadata.get(wanderer.REGIONS_KEY) or []):`
- Replacement: `if not metadata.get("enabled") and name in (metadata.get(wanderer.REGIONS_KEY) or []):`
- Module tests: survived (10 passed). Full suite: survived (2148 passed).

For comparison, ignoring all wanderers (replacement `if False:`) is caught by the full suite, by `tests/core/test_wanderer.py::test_region_delete_is_refused_while_a_wanderer_names_it` and `tests/cli/test_wanderer.py::test_region_delete_names_the_wanderer`.

## What would break unnoticed

A region named by an enabled wanderer could be deleted, leaving an active wanderer bounded to a missing region. New wanderers start disabled, and the existing refusal tests do not catch the loss of the guard for enabled ones.

## Check a new test should make

Run the existing refusal test for both states: with the wanderer disabled and after enabling it, assert that `region_referrers` returns `wanderer NAME (regions)` and that `region.delete_region` raises `ReferencedRecordError`.
