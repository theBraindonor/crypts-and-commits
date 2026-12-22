---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:07:06Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps.'
  'on': '2026-12-22T21:50:52Z'
name: q018-campaign-delete-guard-other-campaigns-rulings-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: No test checks that rulings of another campaign do not block a campaign delete.
  Counting every ruling as a referrer passes the full suite, yet it would refuse valid
  deletes once any ruling exists.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:52Z'
wanderer: mutation-testing
---

# Campaign delete with another campaign's rulings is untested

Module: `cac.core.referrers`. Function: `campaign_referrers`.

## Mutant

- Original: `if metadata.get("campaign") == name:`
- Replacement: `if metadata.get("campaign"):`
- Module tests: survived (10 passed). Full suite: survived (2148 passed).

## What would break unnoticed

Every ruling, live or archived, would count as a referrer of every campaign. Rulings have no delete, so once a project has one ruling, no campaign could be deleted, and the error would name unrelated rulings. The test that covers rulings has only one campaign, and the tests that delete a campaign successfully have no rulings.

## Check a new test should make

Create two campaigns and record a ruling in the first. Assert that `campaign_referrers` for the second, which has no encounters or rulings, is empty and that `campaign.delete_campaign` removes it, while the first campaign's referrers still include the ruling.
