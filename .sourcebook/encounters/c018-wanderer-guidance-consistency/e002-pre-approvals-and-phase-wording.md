---
archived: false
campaign: c018-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-22T03:35:55Z'
depends_on: []
kind: scripted
name: e002-pre-approvals-and-phase-wording
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T04:04:00Z'
---

# Requirements

Finish b023: make the Wanderer Guide's description of pre-approved commands match the Claude wanderer skill exactly, keep quest triage out of a run, and make every other document describe wanderer changes and rumor capture as the Wanderer Guide does. Covers q002 and r024 findings 2, 3 and 5 (b023 items 3 and 5). It builds on e001, which is completed.

1. The Claude wanderer skill pre-approves `cac docs get`, and for quests only `cac quest list`, `cac quest get` and `cac quest create`.
2. The guide lists the pre-approved commands exactly as the skill's `allowed-tools` does, and a test fails if either changes without the other. The guide does not call `gh pr create` read-only.
3. The guide and both skills state as a rule that a run only lists, reads and creates quests, and never updates, promotes, dismisses, reopens, renumbers or archives one. Permissions cannot enforce this, because the skill pre-approves the whole MCP server.
4. The phase guides say a wanderer may make lasting changes only where its Changes Allowed section declares them.
5. No document says that any skill may capture rumors without excepting the wanderer skill.

# Rationale

The guide says the skill pre-approves the `cac` read commands, but `cac docs get`, which the skill tells a run to use for any procedural question, is missing. `cac quest *` also pre-approves triage, which belongs to planning. The guide's sentence about `gh` reads as calling `gh pr create` read-only.

**Why an exact list.** A prose summary cannot be compared with `allowed-tools` reliably, which is how the two drifted. A list of the literal command patterns can be compared as two sets.

**Why a rule as well.** Narrowing the CLI patterns only affects the CLI fallback. In normal use a run calls the MCP tools, which are pre-approved as a whole, and Codex has no skill-level pre-approval.

**Phase guides and mirrors.** Both phase guides define a quest as coming from a workload that "reports what it found instead of changing code", but the Wanderer Guide lets Changes Allowed declare changes that persist. "Any skill captures rumors" appears in the Ownership section of both phase guides, the Planning handoff, both world-planner skill templates and, as "any skill can capture", in `docs/QUICKSTART.md`. The Wanderer Guide says wanderers never capture rumors. r024 named only the development guide; a search on 2026-12-21 found the others.

# Plan

1. **`packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md` (owner).**
   - Replace the prose list in "Pre-approved commands (Claude Code)" with a bulleted list of the literal patterns in inline code, grouped as CAC, Git and pull requests, plus the `crypts-and-commits` MCP server as a whole. Describe `gh pr list` as a read-only check and `gh pr create` as opening the run's pull request. Keep the existing statements about what still prompts, `--force`, workload tools and Codex.
   - State the quest rule in "Quests from a run", and say in the pre-approval section that the MCP server's approval does not extend what a run may do.
2. **Both `templates/skills/{claude,codex}/wanderer/SKILL.md`.** State the same quest rule. In the Claude template's `allowed-tools`, add `Bash(cac docs get *)` and replace `Bash(cac quest *)` with the `list`, `get` and `create` patterns.
3. **Phase guides, `templates/docs/planning-workflow.md` (primary) and `development-workflow.md` (mirror).** In "Quests", replace "instead of changing code" with wording that a wanderer reports findings as quests and makes only the lasting changes its Changes Allowed section declares. In "Ownership", and in planning's "Planning handoff", except the wanderer skill from capturing rumors. Keep shared passages identical in both guides. Make no other edits: both guides are over their release budget, which b021 resolves by restructuring.
4. **Other mirrors.** Make the same rumor correction in both `templates/skills/{claude,codex}/world_planner/SKILL.md` and `docs/QUICKSTART.md`. Update the unreleased wanderer entry in `docs/CHANGELOG.md`. No CLI or MCP contract changes, so `tool-reference.md` needs none.
5. **`packages/crypts-and-commits/tests/core/test_skills.py`.**
   - Add a test that the patterns listed in the guide's pre-approval section equal the `Bash(...)` entries in the Claude template's `allowed-tools`, and that both name the MCP server. Replace the pin on "the read-only `gh pr list` and `gh pr create`".
   - Update the pinned quest entry, and assert that no pattern pre-approves a quest triage command.
   - Pin the quest rule in the guide and both skills.
   - Pin the corrected wording in both phase guides, and assert that no packaged guide or skill says "any skill captures" rumors without the wanderer exception.
6. **Deployment.** Do not edit `.claude/skills/` or `.agents/skills/`. Ask the developer to run `cac bootstrap init`, which also deploys e001's skill changes.

# Verification

- The new and updated tests pass. Temporarily removing one pattern from the template, and separately from the guide, makes the comparison test fail; both edits are then reverted.
- The shared Quests and Ownership passages are identical in the two phase guides.
- A search of the packaged docs and skills, README and `docs/` finds no remaining "instead of changing code" or unqualified "any skill" rumor wording.
- The full test suite passes with nothing skipped or deleted to avoid a failure; the two known phase-guide length warnings remain, at slightly higher counts. `uv run ruff check .` and `uv run ruff format --check .` are clean.
- Each b023 success condition is checked against the finished text.
- The developer has been asked to redeploy the skill copies.

Limit: how Claude Code matches these patterns in a live session is not tested.

## Log

### Review - 2026-12-22T03:54:44Z - John Hoff

PASS-WITH-NOTES, recommend PROCEED. Checked against clean-tests-and-lint, cli-mcp-parity, console-best-practices (not applicable), skills-authored-only-in-templates and workflow-doc-source-of-truth; no conflicts. The Plan edits the owning Wanderer Guide and its affected mirrors together, changes skills only in the packaged templates with developer-run deployment, justifies leaving tool-reference unchanged, respects the phase-guide budget rule, and adds a drift guard between the guide's list and `allowed-tools`. The defects it describes were confirmed in the current files. Notes: (1) wording searches and tests must normalize whitespace, because 'instead of changing code' wraps across lines in both phase guides and a line-based grep finds nothing today; (2) the rumor assertion must also catch 'Any skill captures them', and QUICKSTART's 'any skill can capture' needs the manual search; (3) the comparison test must read only the bulleted patterns, not other inline code in the section; (4) 'any branch may capture rumors' in the Branching Guide and similar wording elsewhere is not covered, so the developer should accept that as out of scope or add an exception; (5) `depends_on` omits e001, though the text says it builds on it. Coverage of b023, q002 and r024 was not independently verified. Proceeding is recommended because the Plan is specific and consistent with lore, and notes 1-3 can be handled within it as written.

### Message - 2026-12-22T03:54:49Z - John Hoff

Main-thread responses to the review; none changes the Plan. (1) Normalize whitespace in the new wording tests and in the Verification search. (2) Make the rumor assertion catch every "any skill" capture form in the packaged guides and skills, and check QUICKSTART in the normalized search. (3) Have the comparison test read only the bulleted patterns in the pre-approval section. (4) Leave the "any branch may capture rumors" wording as proposed out of scope: it says where a rumor may be recorded, not which skill records it, and the corrected rule already says a wanderer run never does. The developer can direct otherwise. (5) Leave `depends_on` empty: e001 is completed, so the link would gate nothing, and the text records the order. Flagged items: the main thread read b023, q002 and r024 when drafting, and Verification checks each b023 success condition; e001 is completed; QUICKSTART and CHANGELOG belong to no documented region.

### Message - 2026-12-22T04:00:28Z - John Hoff

Plan executed with no deviations; review responses 1-3 applied, 4 and 5 left as recorded. The comparison test reads only the bulleted patterns, and removing one pattern from the skill and, separately, from the guide each made it fail; both files were restored. The quest test takes the command names from the CLI itself, so a new quest command cannot be pre-approved unnoticed. The Quests and Ownership passages are identical in both phase guides. A whitespace-normalized search of 34 files finds no "instead of changing code" and no unqualified "any skill" rumor wording. Full suite, run as parallel parts covering every collected test: 2,058 passed with only the two known phase-guide length warnings (development 41,115 characters, planning 44,041); ruff check and format are clean. A whitespace-only rewrap of one planning paragraph followed, and the guide, skill and template tests were rerun. All five b023 success conditions are met by the finished text of e001 and e002. The developer still needs to run `cac bootstrap init`.

### Completed - 2026-12-22T04:04:00Z - John Hoff

Developer confirmed completion. Verification passed: 2,058 tests, with only the two known phase-guide length warnings, and clean ruff checks. Skill redeployment is still to be run by the developer; a live wanderer run was not part of this verification.
