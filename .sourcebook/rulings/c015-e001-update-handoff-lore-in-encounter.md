---
archived: false
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:42:31Z'
encounter: e001-main-thread-review-response
history:
- action: canonize
  by: John Hoff
  message: 'c015/e001 (2026-12-20): the workflow-doc-source-of-truth lore body''s
    development-workflow.md bullet now says "encounter handoffs" instead of "Codex
    handoffs" (summary unchanged). In the same encounter, development-workflow.md''s
    "Codex encounter handoffs" section was renamed "Encounter handoffs" and its opening
    generalized to both campaign-manager flavors, with no parallel paragraph added.
    Canonized in-encounter at the developer''s direction to keep the change contained.'
  'on': '2026-12-20T18:47:04Z'
name: c015-e001-update-handoff-lore-in-encounter
origin: Developer (GM), c015 e001 review response 2026-12-20, after the independent
  review rejected the first revision (REVISE) under workflow-doc-source-of-truth
resolution: 'c015/e001 (2026-12-20): the workflow-doc-source-of-truth lore body''s
  development-workflow.md bullet now says "encounter handoffs" instead of "Codex handoffs"
  (summary unchanged). In the same encounter, development-workflow.md''s "Codex encounter
  handoffs" section was renamed "Encounter handoffs" and its opening generalized to
  both campaign-manager flavors, with no parallel paragraph added. Canonized in-encounter
  at the developer''s direction to keep the change contained.'
status: canonized
summary: e001 generalizes development-workflow's "Codex encounter handoffs" section
  to "Encounter handoffs" for both campaign-manager flavors instead of adding a parallel
  paragraph, and updates the workflow-doc-source-of-truth lore wording ("Codex handoffs"
  -> "encounter handoffs") inside the same encounter rather than deferring it to planning
  through a rumor, to keep the change contained.
updated_by: John Hoff
updated_on: '2026-12-20T18:47:04Z'
---

## Decision

- Revise e001's guide change to generalize the existing `## Codex encounter handoffs` section of `development-workflow.md` to `## Encounter handoffs`, covering both campaign-manager flavors, instead of adding a parallel paragraph to "Review flow".
- Update the `workflow-doc-source-of-truth` lore body's "Codex handoffs" wording to "encounter handoffs" as part of e001 itself. No rumor is captured for it.

## Context

The independent review of e001 returned REJECT / REVISE: the Plan left the existing "Codex encounter handoffs" section untouched, so after porting the handoffs to the Claude template that section would be inaccurate and the rule duplicated. The reviewer noted the lore's "Codex handoffs" wording would also go stale and treated that as a planning matter. The main thread proposed a rumor for planning; the developer declined it and directed applying the lore update within this encounter to keep the change contained.

## Consequences

- e001's Plan renames and rewords the guide section, points the docs test at it, and includes the lore body edit (world-manager lore update, summary unchanged) during execution.
- Planning has no separate follow-up for this wording.
