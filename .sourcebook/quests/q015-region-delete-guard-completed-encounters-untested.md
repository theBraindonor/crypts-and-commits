---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:06:52Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps. b030 covers every encounter status, not only completed.'
  'on': '2026-12-22T21:50:49Z'
name: q015-region-delete-guard-completed-encounters-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps. b030 covers every encounter status, not only completed.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: No test checks that a completed encounter in an unarchived campaign blocks
  deleting its region. Ignoring completed encounters passes the full suite, although
  the documented rule covers encounters of any status.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:49Z'
wanderer: mutation-testing
---

# Region delete guard for completed encounters is untested

Module: `cac.core.referrers`. Function: `region_referrers`.

## Mutant

- Original: `            if name in (frontmatter.load(path).get(encounter.REGIONS_KEY) or []):`
- Replacement: `            if frontmatter.load(path).get("status") != "completed" and name in (frontmatter.load(path).get(encounter.REGIONS_KEY) or []):`
- Module tests: survived (10 passed). Full suite: survived (2148 passed).

## What would break unnoticed

The docstring promises that unarchived encounters of any status in a live campaign block a region delete. With this mutant, a region used only by completed encounters of a live campaign could be deleted, leaving those encounters naming a missing region. The referrer tests use draft encounters for the refusal cases. Their only finished encounter is abandoned and in an archived campaign, where it is meant not to block.

Only `completed` was tried. The same missing check probably applies to the other non-draft statuses.

## Check a new test should make

Parametrize over every encounter status in an unarchived campaign, with the encounter assigned to the region. For each, assert that `region_referrers` lists the encounter and that `region.delete_region` raises `ReferencedRecordError`.
