---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T23:43:44Z'
encounter: e002-uv-documented-commands
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: completed in c010/e002; the console-best-practices
    example now uses `[tool.uv.workspace]`. No further record change needed.'
  'on': '2026-12-20T02:36:43Z'
name: c010-e002-rewrite-console-lore-example
origin: Developer (GM), c010/e002 after independent review REJECT
resolution: 'Planning session 2026-12-19: completed in c010/e002; the console-best-practices
  example now uses `[tool.uv.workspace]`. No further record change needed.'
status: noted
summary: The console-best-practices lore's past-bug example (`[tool.pdm.workspace]`
  vanishing from `cac ... get` output) is rewritten to `[tool.uv.workspace]` rather
  than kept as history, so no PDM text remains in live context records.
updated_by: John Hoff
updated_on: '2026-12-20T02:36:56Z'
---

## Decision

Rewrite the `console-best-practices` lore's example of the past markup bug from `[tool.pdm.workspace]` to `[tool.uv.workspace]`, in both the summary and the body sentence ("discovered the hard way ..."). Do not keep it as a historical exception.

## Context

The independent review of e002 found that this lore was missing from the encounter's sourcebook scope. Its body sentence describes a past bug, so the reviewer asked the GM to choose between rewriting it and keeping it as history.

## Consequences

- The lesson is unchanged: bracketed config text was silently stripped. The example only changes which table name illustrates it.
- Together with c010-e002-replace-every-pdm-reference, no live lore, region or world record keeps PDM text.
