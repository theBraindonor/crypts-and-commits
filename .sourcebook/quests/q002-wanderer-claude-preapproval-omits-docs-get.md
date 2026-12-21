---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T16:07:17Z'
history: []
name: q002-wanderer-claude-preapproval-omits-docs-get
origin: documentation-consistency wanderer run documentation-consistency-20261221T160543Z
  at c775da9 (wanderer-guide.md vs Claude wanderer SKILL.md template)
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T160543Z
status: open
summary: The Wanderer Guide says the Claude Code wanderer skill pre-approves the cac
  "read" commands a run needs, and both wanderer templates tell a run to read cac
  docs get wanderer-guide / tool-reference / branching-guide as the CLI fallback.
  The Claude template's allowed-tools omits Bash(cac docs get *), so the documented
  CLI-fallback doc reads prompt. The guide's "read-only gh pr list and gh pr create"
  also wrongly calls gh pr create read-only.
updated_by: John Hoff
updated_on: '2026-12-21T16:07:17Z'
wanderer: documentation-consistency
---

## Inconsistency

The Wanderer Guide's list of pre-approved commands does not match the Claude wanderer template's `allowed-tools`, specifically for the CLI fallback of the doc reads the skill itself requires.

## Source locations and conflicting statements

1. **`packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md`**, Authorization > "Pre-approved commands (Claude Code)": "The Claude Code skill pre-approves only what a run needs: the `cac` index, read, travel and quest commands, read-only Git, ... the read-only `gh pr list` and `gh pr create`."
2. **`packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md`**
   - frontmatter `allowed-tools`: `Bash(cac index *), Bash(cac world get *), Bash(cac wanderer get *), Bash(cac region get *), Bash(cac lore get *), Bash(cac travel *), Bash(cac quest *), ...`. It has no `Bash(cac docs get *)`.
   - body, second paragraph: "The procedure's owner is ...docs_get("wanderer-guide") / cac docs get wanderer-guide; read it for any procedural question. Exact contracts are in ... / cac docs get tool-reference; worktree creation is in ... / cac docs get branching-guide."

When the MCP server is unavailable, the skill sends a run to `cac docs get ...` for its own procedure. That read command is not pre-approved, which contradicts the guide's claim that the skill pre-approves the read commands a run needs. (The MCP path is unaffected because `mcp__crypts-and-commits` is allowed.)

## Secondary wording defect (same guide sentence)

The guide calls both commands read-only ("the read-only `gh pr list` and `gh pr create`"), but `gh pr create` writes to the remote. The phrase should read along the lines of "the read-only `gh pr list`, and `gh pr create`".

## Test coverage

`packages/crypts-and-commits/tests/core/test_skills.py::test_wanderer_claude_flavor_pre_approves_only_what_a_run_needs` (around line 305) asserts a subset of required entries and some forbidden ones. It does not derive the required `cac` read commands from the CLI fallbacks the body names.

## Owning document

Under `workflow-doc-source-of-truth`, `wanderer-guide.md` owns wanderer procedure and guardrails, including the pre-approval statement, and both wanderer templates mirror it. Resolve the conflict in one of two ways:
- add `Bash(cac docs get *)` to the Claude template, authored in the template only and redeployed by the developer, and pin it in the test; or
- narrow the guide's statement to say that the CLI-fallback doc reads prompt.

The Codex template is unaffected: it has no skill-level pre-approval.
