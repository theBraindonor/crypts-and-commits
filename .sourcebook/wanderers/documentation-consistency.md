---
created_by: John Hoff
created_on: '2026-12-21T06:03:57Z'
enabled: true
memory: 'Last run: 2026-12-23 UTC at 3277d4d, no quests offered. Read both phase guides,
  the Wanderer Guide and both wanderer templates in full; all agree, including the
  new memory rules.

  Fixed and pinned in test_skills.py, no need to recheck closely: q001-q003, q020-q022,
  q028.

  Side observations already logged, omissions rather than conflicts: no text covers
  the uncommitted records of a run that stops before publishing; the phase guides''
  opening primary-home lists omit collision checks.

  Next time: start with git diff from 3277d4d over templates/docs, templates/skills/*/wanderer
  and the two test files. If nothing there changed, a full reread is unlikely to find
  more. After a change, check whether every mirror and exception clause moved with
  it.

  Quests are renumbered on planning, so older travels may name old numbers.'
name: documentation-consistency
regions:
- crypts-and-commits
summary: Read-only wanderer for the crypts-and-commits region that checks procedural
  consistency across the packaged phase guides, the Wanderer Guide, and the Claude
  and Codex wanderer templates. Logs each run and offers deduplicated quests with
  evidence for distinct inconsistencies. Only the travel, any quests and its memory
  persist.
updated_by: John Hoff
updated_on: '2026-12-23T03:52:02Z'
---

## Purpose

Find contradictory or outdated workflow guidance in the crypts-and-commits package. Report evidence so the owners of the affected guidance can resolve it.

## Process

- Compare shared rules in the packaged `planning-workflow.md` and `development-workflow.md` phase guides in `packages/crypts-and-commits/src/cac/core/templates/docs/`.
- Compare `wanderer-guide.md` with the packaged Claude and Codex `wanderer/SKILL.md` templates under `packages/crypts-and-commits/src/cac/core/templates/skills/`, then compare those two templates for procedural agreement. Accept host-specific differences when both implementations preserve the same workflow rules.
- Use the existing doc and skill tests in `packages/crypts-and-commits/tests/core/test_docs.py` and `test_skills.py` to identify what is already covered. Prioritize gaps those tests do not catch.

## Changes Allowed

Only the run's travel, any quests and this wanderer's memory may persist, managed through CAC tools. Leave source code, tests, documentation, templates, and wanderer definitions free of run edits.

## Tools and Techniques Allowed

Use read-only file inspection and CAC read and search tools to gather evidence. Follow the Wanderer Guide for travel logging, the wanderer's memory, archive-inclusive duplicate checks, quest capture, cleanup, and publication.

## Outcome

Offer one quest per distinct new inconsistency. Include both source locations, the conflicting statements, and the document that owns the rule under `workflow-doc-source-of-truth`. Log duplicate findings and record the outcome in the travel if the run finds no inconsistencies.
