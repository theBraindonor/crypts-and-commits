---
archived: false
campaign: c015-main-thread-review-recommendation
created_by: John Hoff
created_on: '2026-12-20T18:34:07Z'
depends_on: []
kind: scripted
name: e001-main-thread-review-response
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T18:50:50Z'
---

## Requirements

Per rulings c015-e001-port-codex-review-handoff-first and c015-e001-update-handoff-lore-in-encounter:

1. The Claude campaign-manager template gains the two reporting sections that today exist only in the Codex template:
   - **Draft handoff** - the substantive, self-contained report after drafting an encounter (identity and purpose, scope and approach, risks and decisions, verification; unscripted handling; depth standard ending "Apply this same standard to the review report below").
   - **Review handoff** - the substantive report after every independent review (verdict and coverage, findings and reasoning, impact and response, state and recommendation, keeping the main thread's own proposed response distinct from the reviewer's recommendation; handling for draft-kept, revised, reviewed and unscripted outcomes; the report supplements, never rewrites, the reviewer's recorded message).
2. The ported text matches the Codex sections in meaning and placement (Draft handoff after the `draft` status paragraphs and before the `draft` → `reviewed` gate; Review handoff after the GM override paragraph and before the reviewer prompt template). Only client-specific tool names differ (`mcp__crypts-and-commits__`-prefixed in the Claude flavor).
3. No review-gate wording changes in either template: steps 1-5, the GM override and the reviewer prompt template stay as they are.
4. `development-workflow.md`'s existing `## Codex encounter handoffs` section, which today says the Codex skill adds the two reports, is generalized to both flavors in place (renamed `## Encounter handoffs`). No parallel description is added elsewhere in the guide, so the rule keeps a single home.
5. The `workflow-doc-source-of-truth` lore body's "Codex handoffs" wording becomes "encounter handoffs", in this encounter.
6. A test pins that both flavors carry both sections, and a docs test pins the generalized guide section.
7. Deployed skill copies (`.claude/skills/`, `.agents/skills/`) are not edited; the developer redeploys.

## Rationale

b020 wants the Claude main thread to recommend its own response to every review note. The Codex template already asks for this through its Review handoff ("how each actionable finding should be addressed", "Keep your own proposed response distinct from the reviewer's recommendation"), added only to Codex in commit e213dd8. The developer suspects the Claude template's missing handoff structure, rather than the gate wording, is why the behavior was not seen, and directed porting it and testing first. The Draft handoff is ported with it because the Review handoff relies on its depth standard ("Apply this same standard to the review report below") and the Claude flavor lacks it too.

The first independent review (REJECT / REVISE under workflow-doc-source-of-truth) found that `development-workflow.md` already describes these reports in a Codex-only section that the port would make inaccurate, and that a new Review flow paragraph would duplicate it. Generalizing that section in place fixes both. The developer directed applying the matching lore wording change here rather than deferring it to planning, to keep the change contained. Whether the port is behaviorally sufficient is evaluated after redeploy, during e002's own review.

## Plan

Paths are under `packages/crypts-and-commits/` unless noted.

1. **Claude template** `src/cac/core/templates/skills/claude/campaign_manager/SKILL.md`, section "Encounter Lifecycle":
   - Insert `### Draft handoff` with the Codex section's text after the region/dependency paragraph that follows **`draft`**, before **`draft` → `reviewed`**.
   - Insert `### Review handoff` with the Codex section's text after the **GM override (REJECT only)** paragraph, before `#### Reviewer subagent prompt template`.
   - Adapt only tool references to the Claude form; the Codex sections contain no tool names, so the text is expected to be identical.
2. **Codex template**: unchanged.
3. **development-workflow.md** `src/cac/core/templates/docs/development-workflow.md`, existing section `## Codex encounter handoffs` (around line 369):
   - Rename the heading to `## Encounter handoffs`.
   - Replace its opening sentence "The Codex `campaign-manager` skill adds two conversational reports." with "Both `campaign-manager` skill flavors (Claude Code and Codex) add two conversational reports." and change "The skill carries the full operative guidance" to "Each skill carries the full operative guidance".
   - Leave the rest of the section's coverage text as is (it already requires the developer-facing review report to keep the main thread's proposed response distinct from the reviewer's recommendation).
   - Add nothing to "Review flow". No other file links to the old heading anchor (checked: no `codex-encounter-handoffs` references in the repository outside `.sourcebook`), and `workflow.md` does not name the section.
4. **Lore** `workflow-doc-source-of-truth` (via the MCP `lore_update` tool, never the file): in the body's `development-workflow.md` bullet, change "Codex handoffs" to "encounter handoffs". The summary does not mention handoffs and stays unchanged.
5. **planning-workflow.md** and **tool-reference.md**: unchanged. planning does not describe the encounter review procedure; no MCP/CLI contract changes.
6. **Tests**:
   - `tests/core/test_skills.py`: add a test parametrized over both flavors asserting the template contains `### Draft handoff` and `### Review handoff`, that the Review handoff includes "Keep your own proposed response distinct from the reviewer's recommendation" and "how each actionable finding should be addressed", and that the two flavors' handoff sections are identical text.
   - `tests/core/test_docs.py`: assert `development-workflow.md` contains `## Encounter handoffs`, that the section states both skill flavors add the reports, and that `## Codex encounter handoffs` is gone.
   - Existing tests stay unchanged and passing (no test pins the old heading).
7. **CHANGELOG** `docs/CHANGELOG.md` (repository root path), `[Unreleased]` → "Changed": one bullet saying the Claude campaign-manager skill now gives the same draft and review reports as the Codex skill.

Phase guides are written in full; the size test only warns (workflow-doc-source-of-truth).

## Verification

- `uv run pytest -q` passes; ruff clean (`uv run ruff check .`, `uv run ruff format --check .`), per `clean-tests-and-lint`.
- `git diff --stat` shows changes only in the Claude campaign-manager template, `development-workflow.md`, `tests/core/test_skills.py`, `tests/core/test_docs.py`, `docs/CHANGELOG.md` and the managed lore record; nothing under `.claude/skills/` or `.agents/skills/`, and the Codex template unchanged.
- Extracting both handoff sections from both templates and diffing them shows no differences.
- `lore_get("workflow-doc-source-of-truth")` shows "encounter handoffs" and no "Codex handoffs".
- Behavioral sufficiency is not verified here: it is evaluated after the developer redeploys, during e002's review (campaign tactics 2-3).

## Log

### Review - 2026-12-20T18:44:55Z - John Hoff

Independent re-review (fresh reviewer, 2026-12-20). PASS-WITH-NOTES. The revised plan meets all applicable lore. workflow-doc-source-of-truth: it generalizes the existing development-workflow.md "Codex encounter handoffs" section in place to "Encounter handoffs" without duplicating it in Review flow; that section holds the only Codex mentions in the guide. It updates the lore's "Codex handoffs" wording in the same change, justifies leaving planning-workflow and tool-reference unchanged, and the guide stays under the 40,000-character budget (39,165 plus a few characters). skills-authored-only-in-templates: only the packaged Claude template is edited; the Codex handoff sections contain no tool names, so an identical port is right; deployed copies are untouched and the developer redeploys. clean-tests-and-lint: pytest and ruff gates are in Verification, with new tests pinning both flavors and the generalized guide section. cli-mcp-parity and console-best-practices: not engaged. Notes: (a) decide whether ruling c015-e001-update-handoff-lore-in-encounter is canonized in this encounter after the lore update, or left recorded for planning triage; (b) do the lore_update only after approved opening; (c) behavioral sufficiency is deferred to e002 by design. Unverified: docs/CHANGELOG.md [Unreleased] structure was outside the region path and not checked. Recommendation: PROCEED. The earlier duplication and inaccuracy defect is resolved, and the remaining notes are process choices, not lore conflicts.

### Opened - 2026-12-20T18:46:23Z - John Hoff

Opened with developer approval. Review notes: (a) canonize ruling c015-e001-update-handoff-lore-in-encounter right after the lore edit, leaving c015-e001-port-codex-review-handoff-first recorded for planning (its outcome is judged after e002); (b) lore_update happens during execution only; CHANGELOG [Unreleased] has a Changed list for the bullet.

### Completed - 2026-12-20T18:50:50Z - John Hoff

Completed with developer confirmation. Verification: uv run pytest -q passed (1944 passed; only warning is the pre-existing planning-workflow size warning covered by b021); ruff check and format --check clean. The Claude template now carries the Codex Draft handoff and Review handoff sections verbatim (parity test test_campaign_template_handoffs_match_across_flavors). development-workflow.md "Codex encounter handoffs" renamed "Encounter handoffs" and generalized to both flavors (39,187 characters). workflow-doc-source-of-truth lore body says "encounter handoffs"; ruling c015-e001-update-handoff-lore-in-encounter canonized; c015-e001-port-codex-review-handoff-first stays recorded for planning. Codex template and deployed copies untouched. Behavioral sufficiency is evaluated after the developer redeploys, during e002's review.
