---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:06:57Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps.'
  'on': '2026-12-22T21:50:50Z'
name: q016-region-delete-guard-disabled-lore-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: No test checks that disabled lore still blocks deleting a region it is assigned
  to. Ignoring disabled lore passes the full suite, yet re-enabling that lore later
  would leave it assigned to a missing region.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:50Z'
wanderer: mutation-testing
---

# Region delete guard for disabled lore is untested

Module: `cac.core.referrers`. Function: `region_referrers`.

## Mutant

- Original: `if name in (metadata.get(lore.ASSIGNED_REGIONS_KEY) or []):`
- Replacement: `if metadata.get("enabled") and name in (metadata.get(lore.ASSIGNED_REGIONS_KEY) or []):`
- Module tests: survived (10 passed). Full suite: survived (2148 passed).

## What would break unnoticed

Disabling lore only changes its `enabled` flag, so it keeps its `assigned_regions`. With this mutant, a region assigned only disabled lore could be deleted, leaving the lore naming a missing region, which would surface when the lore is enabled again. Every lore entry in the referrer tests is enabled.

## Check a new test should make

Assign a lore entry to a region, disable the lore, then assert that `region_referrers` still returns `lore NAME (assigned_regions)` and that `region.delete_region` raises `ReferencedRecordError` and keeps the region.
