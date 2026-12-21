---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T15:51:55Z'
history: []
name: q003-align-claude-wanderer-preapprovals
origin: Documentation consistency travel documentation-consistency-20261221T155015Z
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T155015Z
status: open
summary: Align Claude wanderer pre-approval wording with the scope of its wildcard
  permissions.
updated_by: John Hoff
updated_on: '2026-12-21T15:51:55Z'
wanderer: documentation-consistency
---

## Evidence

- `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md:56–65` and `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md:43–47` describe the pre-approvals as covering only commands a run needs.
- The Claude template frontmatter at `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md:3` pre-approves `Bash(cac quest *)` and the whole CAC MCP server. The run's quest procedure at `:133–155` needs search, get, list and create. `packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md:716–723` assigns promotion, dismissal, reopening, renumbering and archival to planning.

The documented per-run scope and the tool patterns have different boundaries. The Wanderer Guide owns run authorization under `workflow-doc-source-of-truth`. Align its pre-approval description with the template and ensure the description makes clear which actions rely on the skill's instructions. The focused test at `packages/crypts-and-commits/tests/core/test_skills.py:305–312` currently requires the quest wildcard.
