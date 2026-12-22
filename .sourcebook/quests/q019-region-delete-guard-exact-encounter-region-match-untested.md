---
archived: false
boss: b030-delete-guard-and-adoption-test-gaps
created_by: John Hoff
created_on: '2026-12-22T21:07:11Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
    adoption test gaps. b030 covers exact matching for lore and wanderers as well
    as encounters.'
  'on': '2026-12-22T21:50:53Z'
name: q019-region-delete-guard-exact-encounter-region-match-untested
origin: mutation-testing wanderer run mutation-testing-20261222T205634Z at e2f3f96
resolution: 'Planning 2026-12-22: promoted to b030 with the other delete guard and
  adoption test gaps. b030 covers exact matching for lore and wanderers as well as
  encounters.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: mutation-testing-20261222T205634Z
status: promoted
summary: No test checks that an encounter blocks only the exact region it names. Matching
  encounter regions by prefix passes the full suite, yet deleting a region such as
  "backend" would be refused because of "backend-api".
updated_by: John Hoff
updated_on: '2026-12-22T21:50:53Z'
wanderer: mutation-testing
---

# Exact region matching for encounters is untested

Module: `cac.core.referrers`. Function: `region_referrers`.

## Mutant

- Original: `            if name in (frontmatter.load(path).get(encounter.REGIONS_KEY) or []):`
- Replacement: `            if any(item.startswith(name) for item in (frontmatter.load(path).get(encounter.REGIONS_KEY) or [])):`
- Module tests: survived (10 passed). Full suite: survived (2148 passed).

For comparison, the same prefix change on the region check in `lore_referrers` is caught by `test_deletes_succeed_once_unreferenced`, because the fixture has both `clean-code` and `clean-code-extra`.

## What would break unnoticed

An unused region could not be deleted while an encounter names a longer region starting with the same text, and the error would list an encounter that does not reference it. No referrer test has two regions where one name is a prefix of the other.

Only the encounter check was tried. The lore and wanderer checks in the same function use the same fixture names, so they may have the same gap.

## Check a new test should make

Create regions `backend` and `backend-api`, and assign lore, an encounter and a wanderer to `backend-api` only. Assert that `region_referrers` is empty for `backend`, lists all three for `backend-api`, and that `region.delete_region` removes `backend`.
