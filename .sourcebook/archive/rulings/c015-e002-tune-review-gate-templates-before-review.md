---
archived: true
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:59:50Z'
encounter: e002-per-note-review-response-gate
history:
- action: canonize
  by: John Hoff
  message: Added a 'Skill-behavior tuning exception' paragraph to the skills-authored-only-in-templates
    lore body (summary unchanged), generalizing the c015 e002 direct-edit exception
  'on': '2026-12-21T00:41:52Z'
name: c015-e002-tune-review-gate-templates-before-review
origin: John Hoff (GM), c015 e002 review handoff, 2026-12-20
resolution: Added a 'Skill-behavior tuning exception' paragraph to the skills-authored-only-in-templates
  lore body (summary unchanged), generalizing the c015 e002 direct-edit exception
status: canonized
summary: 'For c015''s skill-behavior tuning, the developer directed the agent to edit
  both campaign-manager templates'' review gate directly, outside the encounter''s
  plan-first flow, so the developer can redeploy and continue e002''s review in a
  clean session. This is a deliberate exception to the convention that template changes
  happen only inside an opened encounter: the new behavior has to be deployed before
  it can be evaluated.'
updated_by: John Hoff
updated_on: '2026-12-21T00:41:55Z'
---

## Decision

After e002's first independent review (PASS-WITH-NOTES / PROCEED), the main thread gave per-note responses but no overall recommendation of its own until the developer asked. The developer directed the agent to change both campaign-manager templates (`templates/skills/{claude,codex}/campaign_manager/SKILL.md`) directly, before e002 is revised or reviewed again, so the developer can redeploy them and continue the e002 review in a clean session.

## Context

- c015 tunes agent behavior that only shows after redeploy, in a fresh session. Iterating only through the encounter lifecycle (draft → review → open → implement → redeploy) means the behavior under test cannot inform the review of the change that defines it.
- The direct edit covers the review gate (step 4 per-note responses, the main thread's overall recommendation, the narrowed auto-advance, recording handle-during-execution responses after the lock) and the Review handoff, plus the skill tests that pin that text so the suite stays green.
- The phase guides (`development-workflow.md`, `planning-workflow.md`) are not changed by the direct edit. They temporarily lag the skills (a known `workflow-doc-source-of-truth` gap) until e002 brings them into line.

## Consequences

- e002 stays in `draft`. In the clean session it is revised to cover the work already in the templates (the guides, CHANGELOG, any adjustments to the direct edit) and re-reviewed. The template edit is accounted for in e002's record, not left untracked.
- This is an exception for skill-behavior tuning, not a general license to edit outside an opened encounter.
