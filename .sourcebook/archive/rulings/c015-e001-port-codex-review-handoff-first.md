---
archived: true
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:36:04Z'
encounter: e001-main-thread-review-response
history:
- action: note
  by: John Hoff
  message: A campaign-scoped tactic, fully carried out in c015. The Claude template
    now has the ported draft and review handoffs, and development-workflow.md's 'Encounter
    handoffs' section covers both skill versions (canonized separately via c015-e001-update-handoff-lore-in-encounter).
    The test showed the handoff alone wasn't enough, which led to c015-e002-tune-review-gate-templates-before-review.
    No lore, region or world change needed.
  'on': '2026-12-21T00:41:49Z'
name: c015-e001-port-codex-review-handoff-first
origin: Developer (GM), c015 e001 drafting session 2026-12-20, after the draft noted
  that only the Codex campaign-manager template has a Review handoff section
resolution: A campaign-scoped tactic, fully carried out in c015. The Claude template
  now has the ported draft and review handoffs, and development-workflow.md's 'Encounter
  handoffs' section covers both skill versions (canonized separately via c015-e001-update-handoff-lore-in-encounter).
  The test showed the handoff alone wasn't enough, which led to c015-e002-tune-review-gate-templates-before-review.
  No lore, region or world change needed.
status: noted
summary: c015 first ports the Codex campaign-manager template's review handoff into
  the Claude template, then checks whether that alone produces the main-thread review
  recommendations b020 asks for. The developer suspects this missing structure, not
  the gate wording, explains why the Claude main thread did not recommend responses
  to review notes.
updated_by: John Hoff
updated_on: '2026-12-21T00:41:53Z'
---

## Decision

Update c015 so that it first incorporates the Codex campaign-manager template's review handoff (the "Review handoff" section, which requires a substantive post-review report including impact and proposed responses, kept distinct from the reviewer's recommendation) into the Claude campaign-manager template, and then evaluates whether that is sufficient to get the behavior b020 wants.

## Context

The first e001 draft changed the review-gate wording in both templates and the workflow guides and explicitly left the Claude template without the Codex-only "Review handoff" section, treating flavor structure as out of scope. The developer judged that this structural difference is probably why the expected behavior (the Claude main thread recommending a response to each review note) was not seen, and directed the campaign to port the handoff and test it first.

## Consequences

- c015's tactics and e001 change from gate-wording edits to porting the Codex review handoff into the Claude template.
- Whether the port alone is sufficient is evaluated after the developer redeploys the skills; any remaining b020 changes follow from that evaluation.
