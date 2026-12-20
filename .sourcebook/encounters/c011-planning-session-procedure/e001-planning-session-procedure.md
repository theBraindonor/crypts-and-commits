---
archived: false
campaign: c011-planning-session-procedure
created_by: John Hoff
created_on: '2026-12-20T02:16:15Z'
depends_on: []
kind: scripted
name: e001-planning-session-procedure
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T02:30:22Z'
---

## Requirements

Deliver b011 plus c011's added scope, in skill templates and packaged docs only (no code changes):

1. **Planning never starts without explicit developer confirmation.** A planning session (switching to or synchronizing the planning branch, triaging rumors or rulings, archiving, boss review) starts only after the developer explicitly says yes. Right after a merge into the merge target, the agent reports the integration and may *offer* planning, then waits. Invoking a skill or completing/integrating a campaign is not that confirmation.
2. **A fixed, ordered planning-session procedure** in world-planner (both flavours) and planning-workflow.md:
   0. Confirm with the developer that a planning session should start (requirement 1).
   1. Review what changed: compare the merge target with the planning branch (mostly completed campaigns' postmortems, not source), then synchronize planning from the merge target.
   2. Triage every unarchived recorded ruling: canonize (with the developer-approved lore/region/world changes) or note, then archive.
   3. Triage every open rumor: renumber collisions, promote to a boss or dismiss with a reason, then archive resolved rumors (including previously promoted rumors whose bosses are done).
   4. Archive completed work: integrated terminal campaigns (their encounters and current bosses move with them).
   5. Review all remaining bosses: clarity, dependency chains, open questions, readiness; end with a clear set of campaign-ready bosses.
   6. Open a PR (or the project's integration path) from planning to the merge target whose description lists campaign-ready bosses and any items left open; the planning branch is long-lived and kept after merge.
3. **Per-step approval** (ruling `c011-e000-per-step-planning-approval`): at each step the agent presents what it found and what it proposes, and stops for the developer's approval before applying that step's sourcebook changes. No step's decisions are batched to the end or applied unattended. Read-only orientation within a step needs no extra approval.
4. **"Where possible" is explicit:** an item needing a developer decision that cannot be made in-session stays open (unarchived) and is listed in the PR description.
5. Publication (push/PR) still requires the developer's authorization as today; skill invocation never grants it.

## Rationale

The agent twice started planning on its own after merging a PR into main. The trigger is packaged guidance phrased as the next action after integration: `branching-guide.md` step 7 ("Synchronize planning from accepted main. Triage…"), and world-planner's "On synchronized planning, triage…" paragraphs. Planning sessions also varied each time; b011 fixes their shape. The developer chose per-step approval because batching would let the agent make significant sourcebook decisions without input.

## Plan

All paths under `packages/crypts-and-commits/src/cac/core/templates/`. Deployed copies under `.claude/skills/` and `.agents/skills/` are not edited (`skills-authored-only-in-templates`); the developer redeploys with `cac bootstrap init`.

1. **world-planner skills** — `skills/claude/world_planner/SKILL.md` and `skills/codex/world_planner/SKILL.md` (kept identical apart from the claude-only `allowed-tools` frontmatter line and the `mcp__crypts-and-commits__` tool prefix):
   - Add a `## Planning session` section after "Start with context" stating the confirmation rule, the six ordered steps, per-step approval, open items surfaced in the PR, and that the planning branch is kept. Steps reference the existing tool tables/paragraphs rather than repeating them.
   - Reword the "Synchronize accepted merge-target history into planning…" sentence and the two "On synchronized planning, triage…" openers so they read as parts of a confirmed session (e.g. "During a confirmed planning session, …"), not standalone next actions.
   - Update the `description:` frontmatter only if needed to mention the planning-session procedure (keep it one line).
2. **campaign-manager skills** — both flavours: where integration and planning meet ("Post-merge new scope goes back to planning", "integrate cleanup and synchronize planning", "Archive integrated terminal history" paragraph), state that after integration the agent reports it and offers a planning session, never starting one without the developer's explicit confirmation.
3. **planning-workflow.md** (owner): add a `### Planning session` subsection under "Agent planning and campaign workflow" (after "Orient and synchronize") with the confirmation rule, ordered steps, per-step approval, open items in the PR, kept planning branch. Reword "Orient and synchronize" and "Planning handoff" so synchronization/triage/archival happen inside a confirmed session. Keep the file ≤ 40,000 characters (currently ~36,000).
4. **development-workflow.md** (mirror): in "Complete and reactivate" and the "Accepted draft cancelled" reconciliation example, and in "Orient and synchronize" where it mirrors planning, state that after integration planning is offered, not started, and point to planning-workflow's Planning session for the procedure. Stay ≤ 40,000 characters (currently ~34,500).
5. **branching-guide.md**: rewrite step 7 to begin "After integration, offer the developer a planning session; start it only on explicit confirmation", follow the ordered procedure with per-step approval, and state the planning branch is kept after its PR merges. Same treatment for "synchronize planning before reselecting" in "Accepted registration, cancelled before execution".
6. **workflow.md** router: only if its planning entry needs a pointer to the Planning session subsection.
7. **tool-reference.md / migration-guide.md**: no tool contract changes, so no tool-reference update expected; add a short migration-guide note only if it describes planning steps that become inaccurate (check with grep).
8. **Tests**: run `tests/core/test_skills.py`, `test_templates.py`, `test_docs.py`, `test_boss_docs.py`, `tests/mcp/test_docs.py`; adjust any pinned text that legitimately changed. Add a small test asserting both world-planner flavours and planning-workflow.md contain the planning-session confirmation rule, so it can't silently regress.
9. **docs/CHANGELOG.md**: entry under the unreleased/0.5.0 section.

## Verification

- `grep -rn -i "synchroni" ` over the templates shows every planning-sync mention is inside a confirmed-session context or an offer.
- Claude and Codex world-planner templates differ only by the frontmatter `allowed-tools` line and tool prefix (normalized diff); same check for campaign-manager's changed paragraphs.
- planning-workflow.md and development-workflow.md each ≤ 40,000 characters (enforced by `tests/core/test_docs.py`).
- `uv run pytest -q` passes; `uv run ruff check .` zero errors; `uv run ruff format --check .` no diffs.
- Developer reads the new world-planner Planning session section and the branching-guide step 7 and confirms they express the confirmation rule and per-step approval.

## Log

### Review - 2026-12-20T02:18:08Z - John Hoff

PASS-WITH-NOTES. All five applicable lore items checked. skills-authored-only-in-templates honored (packaged templates only; developer redeploys). workflow-doc-source-of-truth honored: planning-workflow.md updated as owner with development-workflow.md and branching-guide as mirrors; tool-reference no-change justified; both phase guides stay under 40,000 characters (currently 36,032 / 34,525). clean-tests-and-lint covered by Verification. cli-mcp-parity and console-best-practices not applicable. Notes for execution: (1) reconcile "Actions not separately gated" in both guides with the new per-step approval, or make explicit that planning-session gates are among the authorization rules it defers to; (2) consider stating the confirmation rule in the "Ownership" authorization paragraph in both guides; (3) reword development's mirrored "Orient and synchronize" identically to planning's rather than only adding a pointer; (4) also fix branching-guide line 30's "synchronize … before editing goals" sentence; (5) clarify that a developer-requested ad-hoc planning task counts as confirmation; (6) keep the new regression test to a stable key phrase rather than pinned prose.

### Message - 2026-12-20T02:20:31Z - John Hoff

Review note 5 resolved by the developer (ruling c011-e001-only-direct-confirmation-counts): only a direct confirmation of the presented step authorizes it. An ad-hoc planning request, or any reply other than a plain yes, means the agent revises the step's plan, re-presents it, and asks for confirmation again. Execution adds this to the world-planner Planning session section (both flavours), planning-workflow.md's Planning session subsection and the mirrors, alongside review notes 1-4 and 6.

### Opened - 2026-12-20T02:21:00Z - John Hoff

Opened with developer approval; executing the Plan plus review notes 1-4, 6 and the note-5 ruling.

### Message - 2026-12-20T02:29:20Z - John Hoff

Execution done. world-planner (both flavours): new "Planning session" section (direct-confirmation start, six ordered steps, per-step direct confirmation with re-plan on any other reply, ad-hoc requests propose a plan first, open items in the PR, planning branch kept, step-6 confirmation authorizes that publication only); "Start with context" sync sentence, goal-edit authorization line and both triage openers reworded to confirmed-session context; description mentions confirmed step-by-step sessions. campaign-manager (both flavours): post-integration offer-not-start rule, archival in a confirmed session, cancelled-draft offers to synchronize. planning-workflow.md: new "### Planning session" subsection; identical mirrored edits with development-workflow.md to "Actions not separately gated" (review note 1), Ownership authorization paragraph (note 2), "Orient and synchronize" (note 3) and the cancelled-draft reconciliation example; planning handoff reworded; development "Complete and reactivate" offers planning after integration. branching-guide.md: line-30 sentence (note 4), example step 1, step 7 rewritten as an offer plus the ordered per-step procedure and final PR keeping planning, cancelled-registration and locally-completed-prerequisite paragraphs. migration-guide.md: 0.4.0 to 0.5.0 adoption note. workflow.md and tool-reference.md unchanged (no routing or contract change). tests/core/test_skills.py: parametrized stable-phrase test over both skill flavours and three docs (note 6). docs/CHANGELOG.md entry. Verification: planning-sync mentions all in confirmed/offer context; world-planner flavours identical after normalization, campaign-manager changed lines identical in both; guides 38,331 / 34,679 chars; uv run pytest -q 1836 passed; ruff check clean; ruff format --check clean (format applied to the new test). Remaining: developer reads the new sections and confirms.

### Completed - 2026-12-20T02:30:22Z - John Hoff

Verification passed (tests, ruff, flavour parity, guide sizes, planning-sync wording); developer read the new Planning session text and branching-guide step 7 and confirmed completion.
