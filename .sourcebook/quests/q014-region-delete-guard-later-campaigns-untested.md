---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:06:47Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps.'
  'on': '2026-12-22T21:50:48Z'
name: q014-region-delete-guard-later-campaigns-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: No test puts a region's encounter in any campaign but the first. Stopping
  the scan at the first campaign, or at a campaign without encounters, passes the
  full suite, yet region_delete could then leave dangling region names on encounters.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:48Z'
wanderer: mutation-testing
---

# Region delete guard across several campaigns is untested

Module: `cac.core.referrers`. Function: `region_referrers`.

## Mutants

1. A campaign without encounters ends the scan.
   - Original: `            continue\n        for path in sorted` (the `continue` under `if not directory.is_dir():`)
   - Replacement: `            break\n        for path in sorted`
   - Module tests: survived (10 passed). Full suite: survived (2148 passed).
2. Only the first campaign is scanned.
   - Original: `in campaign.list_campaigns(root):`
   - Replacement: `in campaign.list_campaigns(root)[:1]:`
   - Module tests: survived (10 passed). Full suite: survived (2148 passed).

`\n` stands for a line break in the exact text.

## What would break unnoticed

A region named only by encounters in a later campaign would look unreferenced. `region_delete` would succeed and leave those encounters naming a region that no longer exists. The `linked` fixture has two campaigns with encounters, but the region checked (`backend`) is only used in the first, `c001-live`, and the second campaign's `frontend` region is never checked.

## Check a new test should make

Create three campaigns in name order: one with no encounters, one with an encounter not in the region, and one with an encounter assigned to the region. Assert that `region_referrers` returns exactly the third campaign's encounter, and that `region.delete_region` raises `ReferencedRecordError` and keeps the region.
