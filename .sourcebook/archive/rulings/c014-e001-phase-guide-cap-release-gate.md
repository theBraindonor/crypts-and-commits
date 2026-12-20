---
archived: true
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:10:35Z'
encounter: e001-quest-core
history:
- action: canonize
  by: John Hoff
  message: 'Planning 2026-12-20: the workflow-doc-source-of-truth lore summary and
    body now describe the 40,000-character phase-guide limit as a budget and release
    gate rather than a per-change limit: tests/core/test_docs.py warns without failing,
    work writes complete guidance without condensing to fit, and a guide over budget
    is brought back within it by deliberate planned work before a release, never inside
    an unrelated change. Implementing the gate in the pre-release check and bringing
    planning-workflow.md (42,351 characters) back within budget is captured as a new
    boss during this session''s boss review.'
  'on': '2026-12-20T17:09:40Z'
name: c014-e001-phase-guide-cap-release-gate
origin: Developer (GM), c014 e001 drafting session 2026-12-20, after the revised draft
  noted planning-workflow.md at about 39,090 of 40,000 characters
resolution: 'Planning 2026-12-20: the workflow-doc-source-of-truth lore summary and
  body now describe the 40,000-character phase-guide limit as a budget and release
  gate rather than a per-change limit: tests/core/test_docs.py warns without failing,
  work writes complete guidance without condensing to fit, and a guide over budget
  is brought back within it by deliberate planned work before a release, never inside
  an unrelated change. Implementing the gate in the pre-release check and bringing
  planning-workflow.md (42,351 characters) back within budget is captured as a new
  boss during this session''s boss review.'
status: canonized
summary: The 40,000-character phase-guide cap is a hedge against complexity and size,
  not a technical limit. It moves from a hard per-change limit to a release gate.
  Guide updates are written in full with no attempt to stay under it, and the per-guide
  cap test warns instead of failing until planning designs the gate.
updated_by: John Hoff
updated_on: '2026-12-20T17:09:46Z'
---

## Decision

- The 40,000-character limit on each phase workflow guide (`planning-workflow.md`, `development-workflow.md`) is a **hedge** against growing complexity and size. It is not a firm technical limit.
- It changes from a hard limit on individual work, currently enforced on every change by `tests/core/test_docs.py`, to a **release gate**.
- Work updates the guides with the complete guidance it needs, **without trying to stay under the limit**. Existing wording is not tightened or condensed to make room. New text is not compressed to fit either.
- Until planning designs the release gate, the per-guide cap test **warns rather than fails**: it emits a pytest warning naming the guide and its size. Routine `uv run pytest -q` runs stay green, and the overage stays visible.
- Only the intent is recorded here. How the release gate works (where it runs, what it blocks, how overages are resolved before release) is left for the next planning session to design.

## Context

The revised c014/e001-quest-core draft must add quest record semantics to `planning-workflow.md`, which is already at about 39,090 of its 40,000 characters. The draft's fallback was to tighten wording elsewhere in the guide. The developer rejected any tightening until there is a fully working process. Asked what e001 should do with the cap test, the developer chose warn-not-fail, and added that the guide updates must be written without even trying to stay under the limit.

## Consequences

- e001 converts the per-guide cap assertion in `tests/core/test_docs.py` into a warning that cites this ruling. It writes the quest guidance in full, as normal guide text rather than a squeezed delta.
- The `workflow-doc-source-of-truth` lore currently says the cap is enforced per guide by `tests/core/test_docs.py`, and that the cap wins over deduplication only when needed. Planning should canonize this ruling into that lore along with the release-gate design.
- The concern the cap hedges against (MCP-client headroom, guide size and complexity) still stands. It is checked at release instead of on every change.
