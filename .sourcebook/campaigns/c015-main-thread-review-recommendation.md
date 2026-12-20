---
archived: false
bosses:
- b020-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:31:40Z'
name: c015-main-thread-review-recommendation
status: draft
updated_by: John Hoff
updated_on: '2026-12-20T18:31:40Z'
---

# c015 Main-thread review recommendation

## Objective

Vanquish **b020-main-thread-review-recommendation**: after every independent encounter review, the campaign-manager main thread proposes its own reasoned response to each finding and note before asking to open. A proposed draft change after PASS-WITH-NOTES / PROCEED keeps the encounter in `draft` until the developer decides.

## Tactics

1. **One scripted encounter** covering, together:
   - both campaign-manager templates (`claude` and `codex`), in their "Apply the review outcome from the main thread" step and the reporting step 5;
   - the encounter review gate in `development-workflow.md`, plus any mirror in `planning-workflow.md`, per `workflow-doc-source-of-truth`;
   - the skill tests that pin this text, including `test_campaign_review_recommendation_preserves_developer_choice`.

   Templates only; the developer redeploys the copies in this repo.
2. **Region:** `crypts-and-commits`.
3. **Verification:** `uv run pytest -q` and ruff clean (`clean-tests-and-lint`). The phase guides only need to warn on size, not stay under it.
4. **Test it during b016:** the changed behaviour only takes effect after the developer redeploys the skills. b016's multi-encounter campaign is where it gets real use, so any follow-ups go back to planning as rumors.

## Out of scope

- Changes to the reviewer subagent's prompt or verdicts (b018's work).
- Any enforcement in core code; the review gate stays skill guidance.

## Success conditions

Every b020 success condition is met: both skill versions and the owning guide agree, deployed copies are untouched, and tests and ruff are clean.
