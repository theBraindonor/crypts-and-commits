---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T23:34:52Z'
encounter: e002-uv-documented-commands
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: completed in c010/e002; a lore search finds
    no remaining PDM text. No further record change needed.'
  'on': '2026-12-20T02:36:42Z'
name: c010-e002-replace-every-pdm-reference
origin: Developer (GM), c010/e002 scoping
resolution: 'Planning session 2026-12-19: completed in c010/e002; a lore search finds
  no remaining PDM text. No further record change needed.'
status: noted
summary: 'e002 replaces every PDM reference with uv: documented commands and descriptions,
  the sourcebook''s clean-tests-and-lint lore, crypts-and-commits region and demo-api-uses-cac-core-directly
  lore (exact wording approved by the developer before applying), and the `[tool.pdm...]`
  sample bracketed text in CLAUDE.md, tool-reference.md and CLI test fixtures.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:56Z'
---

## Decision

e002 removes every PDM reference from this repository and its sourcebook, replacing each with its uv equivalent:

1. Documented commands and tooling descriptions (CLAUDE.md, AGENTS.md, README.md, packages/demo-api/README.md, the test_bootstrap.py example command).
2. Sourcebook records that still say PDM: the `clean-tests-and-lint` lore (summary and body commands), the `crypts-and-commits` region (summary and body), and the `demo-api-uses-cac-core-directly` lore body. The exact replacement text is shown to the developer for approval before it is applied through the lore/region tools.
3. Sample bracketed text used to show literal `[...]` survives Rich output (`[tool.pdm.workspace]` / `[tool.pdm]` in CLAUDE.md, the packaged tool-reference.md, and the CLI test fixtures) becomes `[tool.uv.workspace]` / `[tool.uv]`.

## Context

After e001 moved configuration to uv, the developer was asked whether e002 should also cover the sourcebook wording and the sample bracketed strings, which are not tooling references. The developer chose both, consistent with replacing every PDM reference with uv.

## Consequences

- The sample-text change is behavior-neutral: any bracketed text exercises the same `markup=False` path.
- Archived history (for example rumor r010's name and text) is a historical record and is not rewritten.
- e002's Verification can require that no PDM text remains outside archived history and the CHANGELOG migration entry.
