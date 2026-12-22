---
archived: false
boss: b031-recovery-and-rebuild-test-gaps
created_by: John Hoff
created_on: '2026-12-22T22:49:16Z'
history:
- action: promote
  by: John Hoff
  message: Renumbered from q024 on planning; its travel names the old number.
  'on': '2026-12-22T23:42:56Z'
name: q029-orphan-rebuild-test-depends-on-campaign-delete-refusal
origin: unit-test-smells wanderer run on index_snapshot, 2026-12-22
resolution: Renumbered from q024 on planning; its travel names the old number.
run_commit: 10698554a6bb021c23fa61dac25ec21217ca3991
run_log: unit-test-smells-20261222T224732Z
status: promoted
summary: 'Integration drift in tests/core/test_index_snapshot.py: test_rebuild_retains_orphan_encounters
  checks that an index rebuild keeps orphan encounters, but also asserts that campaign.delete_campaign
  raises referrers.ReferencedRecordError. A deliberate change to the delete guard
  breaks it although rebuilding is unchanged; this already happened once, in c008/e002.
  The refusal is covered by test_referrers.py and test_search_index.py.'
updated_by: John Hoff
updated_on: '2026-12-22T23:42:56Z'
wanderer: unit-test-smells
---

# Orphan rebuild test depends on the campaign delete refusal

This finding comes from reading the code. No test or other code was run.

- **Module:** `index_snapshot` (`packages/crypts-and-commits/src/cac/core/index_snapshot.py`)
- **Test:** `test_rebuild_retains_orphan_encounters` in `packages/crypts-and-commits/tests/core/test_index_snapshot.py`, lines 259-267
- **Smell:** integration drift

## Evidence

The test checks that a rebuild keeps an encounter whose campaign file is gone, and that the index is then fresh. Its setup is lines 260 and 264: create an encounter, then unlink the campaign file. Lines 261-263 add a check of something else:

```python
# Supported deletes now refuse to orphan encounters; older libraries could leave them behind.
with pytest.raises(referrers.ReferencedRecordError):
    campaign.delete_campaign(tmp_path, "c001-work")
```

The refused delete changes nothing, so it creates none of the state the test needs. It comes from `delete_campaign` (`campaign.py:269-276`) calling `referrers.ensure_unreferenced` (`referrers.py:78-84`). Neither `index_snapshot.py` nor `search_index.rebuild_index` uses `referrers` or the delete guard.

## A change that breaks it

Suppose `delete_campaign` is changed to report remaining encounters with a campaign-specific error that is not a `ReferencedRecordError`, as it already does for linked bosses with `CampaignLinkedError`. Then:

1. Line 263 raises the new error.
2. `pytest.raises(referrers.ReferencedRecordError)` does not catch it, so the test fails at line 262.
3. The rebuild and its assertions (lines 265-267) are never reached, although their behavior is unchanged.

This has happened before. The test originally made its orphan by calling `delete_campaign`. When c008/e002 (commit 4be2376) made that delete refuse, the test had to be edited. The edit added the unlink, which removed the need for the delete call, but kept the call as an assertion.

## Coverage elsewhere

The refusal is already checked by the tests that own it:

- `tests/core/test_referrers.py`: `test_refused_delete_lists_every_referrer_and_changes_nothing`, campaign case, checks the error type, the message, the unchanged files and the index.
- `tests/core/test_search_index.py`: `test_delete_campaign_removes_only_its_own_row` checks the refusal and the unchanged row counts.

## A better test

Create the encounter, unlink the campaign file, rebuild, then check freshness and the search hit. Drop the `pytest.raises` block and the `referrers` import, which nothing else in the file uses. Keep a short comment saying that older libraries could leave orphans behind.

The cost is modest: one unneeded failure whenever the delete guard changes.
