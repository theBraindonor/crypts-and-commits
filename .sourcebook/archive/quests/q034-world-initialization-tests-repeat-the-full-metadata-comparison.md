---
archived: true
boss: null
created_by: John Hoff
created_on: '2026-12-23T03:53:07Z'
history:
- action: dismiss
  by: John Hoff
  message: 'Planning 2026-12-22: the overlap is real but costs almost nothing. The
    two narrow tests name the broken field when they fail, which the full metadata
    comparison does not, so they are kept.'
  'on': '2026-12-23T04:16:28Z'
name: q034-world-initialization-tests-repeat-the-full-metadata-comparison
origin: unit-test-smells wanderer run unit-test-smells-20261223T035122Z at 3277d4d
resolution: 'Planning 2026-12-22: the overlap is real but costs almost nothing. The
  two narrow tests name the broken field when they fail, which the full metadata comparison
  does not, so they are kept.'
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
run_log: unit-test-smells-20261223T035122Z
status: dismissed
summary: Two world initialization tests, for the created/updated fields and the schema
  version, repeat checks that test_read_world_returns_metadata_and_body already makes
  by comparing the whole metadata of the same new world. They appear to add no protection.
  Confirm with a mutation check before removing or merging them.
updated_by: John Hoff
updated_on: '2026-12-23T04:16:30Z'
wanderer: unit-test-smells
---

# Two world initialization tests repeat the full metadata comparison

Module: `cac.core.world`. Kind of smell: overcoverage. This finding comes from reading the code; nothing was run. **Confirm it with a mutation check before removing or merging either test.**

All tests are in `packages/crypts-and-commits/tests/core/test_world.py`. The source is `initialize_world` (`src/cac/core/world.py`, lines 43-53), `read_world` (lines 56-59) and `frontmatter_utils.stamp_created` (lines 61-68).

## The remaining test that covers them

`test_read_world_returns_metadata_and_body` (lines 58-74) creates a new world, reads it with `read_world`, and compares the whole metadata dictionary with literal values. A missing, extra or different value fails it. Keep this test.

## Tests that add nothing

Both use the same setup and the same `read_world` call, with no other input or starting state.

`test_initialize_world_sets_created_and_updated_fields` (lines 30-38):

| Assertion | Covered by, in the remaining test |
| --- | --- |
| `created_by` is `John Hoff` | line 69 |
| `created_on` is `2026-07-23T18:04:12Z` | line 70 |
| `updated_by` is `John Hoff` | line 71 |
| `updated_on` is `2026-07-23T18:04:12Z` | line 72 |

`test_initialize_world_stamps_current_schema_version` (lines 338-341):

| Assertion | Covered by, in the remaining test |
| --- | --- |
| `schema_version` equals `SOURCEBOOK_SCHEMA_VERSION` | line 68, which expects `1`, the constant's current value (`core/config.py`, line 35) |

`test_check_schema_version_current` (lines 349-358) also compares a new world's stored version with the constant. That matters after a version bump: if `initialize_world` kept stamping the old number, that test would fail too.

## Cost of keeping them

An intended change to these fields breaks the same check more than once:

- Changing the timestamp format, for example by adding fractions of a second, breaks the first test and the full comparison.
- Renaming `schema_version` breaks the second test and the full comparison.

The cost is small: a few extra lines to update, with no added protection.

## One thing to weigh

The narrow tests have descriptive names, so a failure points at the field directly. A version bump alone breaks only the full comparison, because its expected version is the literal `1`. If the second test is removed, consider using the constant there, together with `test_check_schema_version_current`.
