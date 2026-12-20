---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T01:44:14Z'
encounter: e005-agents-rebuild-index
history:
- action: note
  by: John Hoff
  message: 'Planning session 2026-12-19: governed c010 encounter scoping only; the
    world summary and cli-mcp-parity / workflow-doc-source-of-truth lore were already
    updated in e005.'
  'on': '2026-12-20T02:36:46Z'
name: c010-e005-single-encounter
origin: Developer (John Hoff), c010/e005 drafting, 2026-12-19; scope widened to workflow-doc-source-of-truth
  after the e005 REJECT, 2026-12-19
resolution: 'Planning session 2026-12-19: governed c010 encounter scoping only; the
  world summary and cli-mcp-parity / workflow-doc-source-of-truth lore were already
  updated in e005.'
status: noted
summary: 'All of b010 lands in one encounter (e005): code, tests, skill templates,
  packaged docs, CLAUDE.md/AGENTS.md and CHANGELOG, plus every sourcebook record stating
  the old rule: the world summary, cli-mcp-parity lore and workflow-doc-source-of-truth
  lore. The developer approves the exact world and lore text before it is applied.'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:58Z'
---

## Decision

b010 is delivered in a single encounter, e005, rather than split into a code/docs/skills encounter and a separate instructions/world/lore encounter. Its sourcebook scope is every record that states the old developer-only rebuild rule:
- the world summary;
- the `cli-mcp-parity` lore: the rebuild exception bullet and its closing "developer-only exception" wording;
- the `workflow-doc-source-of-truth` lore: the sentence "The phase guides retain prohibitions on agent-run bootstrap and index rebuild".

The developer approves the exact text before any of it is applied through world-manager tools.

## Context

The rule reversal is one change. workflow-doc-source-of-truth wants code, docs and skills to agree in the same change, and a split would leave the records disagreeing with the code between encounters.

The first e005 draft named only the world summary and `cli-mcp-parity`. The independent reviewer rejected it because `workflow-doc-source-of-truth` still required the phase guides to prohibit agent-run index rebuild. The developer confirmed widening the scope to that lore. All six enabled lore bodies were then checked directly, since the search index was stale, and only these two state the rule.
