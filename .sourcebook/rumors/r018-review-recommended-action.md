---
archived: false
boss: b018-review-recommended-action
created_by: John Hoff
created_on: '2026-12-19T22:49:06Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning session 2026-12-19: captured as proposed goal b018; open questions
    carried into the boss.'
  'on': '2026-12-20T02:39:57Z'
name: r018-review-recommended-action
origin: Developer (GM), during c010-worktree-readiness before reviewing e001/e002
resolution: 'Planning session 2026-12-19: captured as proposed goal b018; open questions
  carried into the boss.'
status: promoted
summary: 'The independent encounter review should end with a recommended next action,
  PROCEED, REVISE or ABANDON, each with a short rationale, so the developer can choose
  among them: proceed with implementation taking the feedback into account, revise
  the encounter based on the feedback, or abandon the encounter.'
updated_by: John Hoff
updated_on: '2026-12-20T02:39:57Z'
---

## Idea

When the independent reviewer subagent finishes reviewing an encounter, the summary of its findings should end with a **recommended action** for the developer, plus a short rationale. The developer can then take one of three actions:

1. **PROCEED**: go ahead with implementation, taking the reviewer's feedback into account.
2. **REVISE**: revise the encounter based on the reviewer's feedback before going further.
3. **ABANDON**: abandon the encounter.

The recommendation is exactly one of `PROCEED`, `REVISE` or `ABANDON`, with a short rationale tied to the findings.

## Why

Today the reviewer returns findings and a lore-compliance verdict (PASS-WITH-NOTES / REJECT / NOT-REVIEWABLE). That verdict says whether the encounter conforms to lore, not what the developer should do next. A notes-heavy PASS may still be better revised, and some encounters turn out not to be worth doing at all. A clear recommendation with its reasoning makes the developer's decision faster and explicit.

## Likely touch points (for planning)

- The reviewer prompt template and the draft -> reviewed gate in the campaign-manager skill templates (Claude and Codex flavors), never the deployed copies.
- `development-workflow.md` (the encounter review gate procedure) and any mirrors, per `workflow-doc-source-of-truth`.

## Open questions

- How does the recommendation relate to the existing verdict and the automatic draft -> reviewed transition on PASS-WITH-NOTES? Does it replace the verdict, sit alongside it, or change when the transition runs, for example only after the developer picks PROCEED?
- Is ABANDON offered before review (from draft), and is the existing GM override of a REJECT still needed once a recommendation exists?
- Should the recommendation and rationale be part of the recorded `encounter_review` message?
