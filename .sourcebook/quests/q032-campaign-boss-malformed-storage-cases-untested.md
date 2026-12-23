---
archived: false
boss: b033-campaign-membership-and-schema-check-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:08:39Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-23T04:16:26Z'
name: q032-campaign-boss-malformed-storage-cases-untested
origin: mutation-testing wanderer run mutation-testing-20261223T035030Z at 3277d4d
resolution: null
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
run_log: mutation-testing-20261223T035030Z
status: promoted
summary: 'The malformed-membership test misses four stored shapes: a non-list bosses
  value, an invalid boss name, boss and bosses both present with one empty, and an
  empty legacy boss. Reading could accept any of them without a test failing.'
updated_by: John Hoff
updated_on: '2026-12-23T04:16:26Z'
wanderer: mutation-testing
---

# Four malformed campaign membership shapes are untested

Module: `cac.core.campaign_bosses`. Functions: `validate` and `read`.

## Mutants

Each changed one behavior. Each survived the module tests (71 passed) and the full suite (2196 passed).

1. `validate` rejects only a null value, not every non-list
   - Original: `if not isinstance(names, list):`
   - Replacement: `if names is None:`
2. `validate` accepts any text as a boss name
   - Original: `boss.validate_name(name)`
   - Replacement: `isinstance(name, str) or boss.validate_name(name)`
3. `read` refuses `boss` and `bosses` together only when both are nonempty
   - Original: `if "boss" in metadata and "bosses" in metadata:`
   - Replacement: `if metadata.get("boss") and metadata.get("bosses"):`
4. `read` treats an empty legacy `boss` as no boss
   - Original: `[] if scalar is None else [scalar]`
   - Replacement: `[] if not scalar else [scalar]`

## What would break unnoticed

These records are refused today. From reading the code, `campaign.read_campaign` would instead accept them:

1. `bosses: goal` would be read as four bosses named `a`, `g`, `l` and `o`, and a mapping would be read as a list of its keys.
2. `bosses: ["../bad"]` would be returned as a boss name.
3. `boss: b001-goal` with `bosses: []` would be read as a campaign with no bosses, hiding the conflict.
4. `boss: ""` would be read as a campaign with no bosses.

In cases 3 and 4, a later write that is not stopped by another check would drop the `boss` field and so erase the evidence.

## Why the tests miss it

`test_malformed_storage_rejected_without_repair` covers only two nonempty fields together, a null `bosses`, a duplicate and a list in `boss`. `test_invalid_group_inputs_fail_before_writes` does pass the text `"b001-goal"`, but without the list check its repeated `0` is still refused as a duplicate. It also passes `"../bad"`, but only as an input, where resolving the reference refuses it too.

## Check a new test should make

Add these stored shapes to `test_malformed_storage_rejected_without_repair`, which already asserts that reading and opening fail and that no file changes:

- `{"bosses": "goal"}` and `{"bosses": {"b001-goal": None}}`
- `{"bosses": ["../bad"]}`
- `{"boss": "b001-goal", "bosses": []}` and `{"boss": None, "bosses": ["b001-goal"]}`
- `{"boss": ""}`

This suggestion comes from reading the code and was not run.
