---
archived: false
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:26:17Z'
depends_on: []
name: b020-main-thread-review-recommendation
status: vanquished
summary: After every independent encounter review, including PASS-WITH-NOTES with
  PROCEED, the campaign-manager main thread proposes its own response to each finding
  and note (change the draft, handle during execution, record a rumor or ruling, or
  defer to planning) with a reason, before asking to open the encounter. A proposed
  draft change keeps the encounter in draft until the developer decides. Follow-up
  to b018. From r021.
updated_by: John Hoff
updated_on: '2026-12-20T20:18:17Z'
---

# b020 Main-thread review recommendation

## Goal

After any independent encounter review, the campaign-manager main thread gives its **own** recommendation for every finding and note, not just the reviewer subagent's PROCEED / REVISE / ABANDON. For each note it proposes one response, with a reason:

- change the draft (when it is still `draft`);
- handle it during execution;
- record a rumor or a ruling;
- defer it to planning.

It does this before asking to open the encounter, and never relies on the reviewer's PROCEED alone.

## Rationale

b018 (vanquished, archived) added the reviewer's recommended action. During c014 the developer noticed that after PASS-WITH-NOTES / PROCEED the main thread only relayed the reviewer's notes; it recommended a response per note only when asked. The campaign-manager templates ("Apply the review outcome from the main thread") ask for a proposed response only for outcomes that do not auto-advance (REVISE, ABANDON, REJECT, NOT-REVIEWABLE). The reviewer is deliberately context-free, so its recommendation addresses lore conformance, not how this session should respond to each note. (Promoted from r021-main-thread-review-recommendation.)

## Decisions (planning 2026-12-20)

- **Auto-advance on PASS-WITH-NOTES / PROCEED:** if the main thread proposes any draft change in response to the review, the encounter stays in `draft` until the developer decides (the `reviewed` transition locks the sections, so a proposed draft change must block it). If every proposed response is handle-during-execution, record a rumor or ruling, or defer to planning, the encounter auto-advances to `reviewed` as today. Either way the main thread's per-note recommendations are presented before asking to open.

## Likely touch points

- Both campaign-manager templates (`templates/skills/{claude,codex}/campaign_manager/SKILL.md`), never the deployed copies.
- `development-workflow.md` (encounter review gate) and any mirrors, per `workflow-doc-source-of-truth`.
- The skill test `test_campaign_review_recommendation_preserves_developer_choice` and any other tests pinning that text.

## Success conditions

- Both campaign-manager flavors require the main thread to propose a reasoned response to every finding and note after every review outcome, before asking to open.
- A proposed draft change after PASS-WITH-NOTES / PROCEED keeps the encounter in `draft` pending the developer's decision; otherwise the auto-advance is unchanged.
- The owning phase guide and its mirrors describe the same gate, synchronized.
- Deployed skill copies are not edited; the developer redeploys.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None.
