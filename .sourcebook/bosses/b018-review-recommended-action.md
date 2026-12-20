---
archived: false
campaign: c012-review-and-sqlite
created_by: John Hoff
created_on: '2026-12-20T02:39:48Z'
depends_on: []
name: b018-review-recommended-action
status: vanquished
summary: The independent encounter review ends with one recommended next action -
  PROCEED, REVISE or ABANDON - with a short rationale tied to its findings, so the
  developer can choose explicitly. Skill templates (campaign-manager, both flavours)
  and development-workflow.md plus mirrors. From r018; open questions on how it relates
  to the existing verdict and the automatic draft -> reviewed transition.
updated_by: John Hoff
updated_on: '2026-12-20T04:11:38Z'
---

# b018 Review recommended action

## Goal

When the independent reviewer finishes reviewing an encounter, its summary ends with a **recommended action** for the developer, exactly one of:

1. **PROCEED** - go ahead with implementation, taking the reviewer's feedback into account.
2. **REVISE** - revise the encounter based on the feedback before going further.
3. **ABANDON** - abandon the encounter.

Each recommendation carries a short rationale tied to the findings.

## Rationale

Today the reviewer returns findings and a lore-compliance verdict (PASS-WITH-NOTES / REJECT / NOT-REVIEWABLE). That verdict says whether the encounter conforms to lore, not what the developer should do next. A notes-heavy PASS may still be better revised, and some encounters turn out not to be worth doing. A clear recommendation with its reasoning makes the developer's decision faster and explicit. (Promoted from r018-review-recommended-action.)

## Likely touch points

- The reviewer prompt and the draft -> reviewed gate in the campaign-manager skill templates (`templates/skills/{claude,codex}/campaign_manager/SKILL.md`), never the deployed copies.
- `development-workflow.md` (the encounter review gate procedure) and any mirrors, per `workflow-doc-source-of-truth`; `tool-reference.md` only if a tool contract changes.
- Any tests pinning skill/doc text; CHANGELOG.

## Success conditions

- Both campaign-manager flavours instruct the reviewer to end with exactly one of PROCEED / REVISE / ABANDON plus a rationale, and say how the developer's choice drives the next step.
- The owning phase guide and its mirrors describe the same gate, synchronized.
- Deployed skill copies are not edited; the developer redeploys.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

- How does the recommendation relate to the existing verdict and the automatic draft -> reviewed transition on PASS-WITH-NOTES? Does it replace the verdict, sit alongside it, or change when the transition runs (for example only after the developer picks PROCEED)?
- Is ABANDON offered before review (from draft), and is the existing GM override of a REJECT still needed once a recommendation exists?
- Should the recommendation and rationale be part of the recorded `encounter_review` message?

## Out of scope

- Code-level enforcement; the review gate stays skill guidance.
