---
archived: false
boss: b020-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T16:54:29Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-20: promoted to new boss b020 as a follow-up to the archived
    b018.'
  'on': '2026-12-20T18:26:30Z'
name: r021-main-thread-review-recommendation
origin: Developer (GM), c014 e003 review, 2026-12-20
resolution: 'Planning 2026-12-20: promoted to new boss b020 as a follow-up to the
  archived b018.'
status: promoted
summary: campaign-manager should have the main agent thread give its own recommendation
  on every review outcome, including PASS-WITH-NOTES with PROCEED. Today the skill
  auto-advances that case and only asks before opening, so the reviewer subagent's
  recommendation stands in for the main agent's and notes go unaddressed.
updated_by: John Hoff
updated_on: '2026-12-20T18:26:30Z'
---

## Observation

During c014 the developer noticed that, after each PASS-WITH-NOTES / PROCEED review, the main thread reported the reviewer's notes without recommending what to do about them. Only when asked did it give its own recommendation for each note (change the draft, handle during execution, or defer to planning).

## Cause in the skill

The campaign-manager templates (both flavors) under "Apply the review outcome from the main thread" tell the main thread to "Explain your proposed response" only for outcomes that do not auto-advance (REVISE, ABANDON, REJECT, NOT-REVIEWABLE). For PASS-WITH-NOTES with PROCEED, the encounter moves straight to `reviewed`, and step 5 only says to report the outcome and ask separately before opening. In practice the recommendation lives only in the reviewer subagent's output. The subagent is deliberately context-free, so its recommendation is about lore conformance, not about how this session should respond to each note.

## Suggested direction (for planning to judge)

- After any review, the main thread proposes its own response to every finding and note: change the draft (if it is still draft), handle during execution, record a rumor or ruling, or defer to planning, with a reason for each.
- It does this before asking to open the encounter, and it never relies on the reviewer's PROCEED alone.
- Decide whether PASS-WITH-NOTES with PROCEED should still auto-advance to `reviewed` when the main thread proposes draft changes in response to the notes, or should stay in draft until the developer decides.
- Update the owning development-workflow text and both campaign-manager templates together, and the skill test `test_campaign_review_recommendation_preserves_developer_choice`.
