---
archived: false
boss: b023-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-21T18:21:06Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
    guidance.'
  'on': '2026-12-21T23:55:38Z'
name: q002-wanderer-pre-approval-list-diverges-from-guide
origin: documentation-consistency wanderer run documentation-consistency-20261221T181929Z
  at c775da9
resolution: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
  guidance.'
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T181929Z
status: promoted
summary: Wanderer Guide says the Claude skill pre-approves the cac "read" commands,
  but the Claude wanderer template's allowed-tools omits cac docs get, which the skill
  itself tells the agent to use for any procedural question. The guide also calls
  gh pr create "read-only".
updated_by: John Hoff
updated_on: '2026-12-21T23:55:38Z'
wanderer: documentation-consistency
---

# Wanderer pre-approval list diverges from the Wanderer Guide

## Conflicting statements

**`packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md` L56-60** (Authorization > Pre-approved commands): "The Claude Code skill pre-approves only what a run needs: the `cac` index, read, travel and quest commands, read-only Git, `git fetch origin`, merges of `origin/` remote-tracking branches, `git add`, `git commit`, `git push`, `git restore`, the read-only `gh pr list` and `gh pr create`."

**`packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md` L3** (`allowed-tools`): pre-approves `cac index *`, `cac world get *`, `cac wanderer get *`, `cac region get *`, `cac lore get *`, `cac travel *`, `cac quest *` - but not `cac docs get *`.

The same template (L17-21) tells the agent: "The procedure's owner is ... docs_get("wanderer-guide") / cac docs get wanderer-guide; read it for any procedural question", plus `cac docs get tool-reference` / `branching-guide`. On the CLI fallback, the read the skill directs prompts, contrary to the guide's "read commands" claim.

Secondary wording issue in the same guide sentence: "the read-only `gh pr list` and `gh pr create`" reads as calling `gh pr create` read-only; it opens a pull request. `tests/core/test_skills.py::test_wanderer_claude_flavor_pre_approves_read_only_pr_listing` pins this exact phrase, so a rewording must update that test too.

## Owner

`wanderer-guide.md` owns the wanderer procedure and its authorization; the Claude template mirrors it (the Codex template has no pre-approval and is unaffected). Resolve either by adding `Bash(cac docs get *)` to the Claude template's allowed-tools, or by narrowing the guide's "read commands" wording to the record reads actually listed.

## Test gap

No test compares the guide's pre-approved command description with the template's `allowed-tools`; only the `gh pr` entries are checked.
