---
archived: false
campaign: c020-release-readiness-and-test-gaps
created_by: John Hoff
created_on: '2026-12-22T17:14:44Z'
depends_on: []
kind: scripted
name: e002-restructure-phase-guides
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T17:28:36Z'
---

# Encounter

## Requirements

Bring both phase guides within their 40,000-character budget by moving content to the guide that should own it, and state the bootstrap exception's exclusions in both (boss b021, quest q001). Sizes at 07ff075, as the budget test measures them: `planning-workflow.md` 44,041 and `development-workflow.md` 41,115.

Paths below are under `packages/crypts-and-commits/`; guides are in `src/cac/core/templates/docs/`.

### What moves out of the planning guide

| Section | Size | Where it goes |
| --- | --- | --- |
| Developer-only maintenance: Bootstrap, Codex patch guard | 3,386 | `migration-guide.md`, in a new section "Bootstrap and deployed guardrails" |
| MCP launcher setting, first paragraph | about 600 | the same new section |
| Sourcebook schema versioning | 842 | `migration-guide.md`, which already states nearly all of it |
| Bosses: Schema and compatibility | 603 | `migration-guide.md`, beside its existing boss compatibility notes |

The second paragraph of "MCP launcher setting" is about branch names, not the launcher. It stays, under "Branch settings".

In their place, a short "Maintenance" subsection under World says what `schema_version` and `mcp_launcher` record, that bootstrap reports a schema mismatch but never migrates, and that the migration guide owns the detail and the Tool Reference the exact contract.

### What changes in the development guide

The Quests section (2,555 characters, a full copy of planning's) becomes a short summary: what a quest is, that only wanderers capture them, that campaigns never capture or triage them, that they never affect bosses or campaigns, and that planning owns their fields, lifecycle and triage. The sentence "It makes only the lasting changes its Changes Allowed section declares, if any." stays, because a shared-rule test pins it in both guides. The Connections entry for quests and the quest numbering rule stay as they are.

### Bootstrap exclusions, in both guides

Where each guide's "Purpose and authority" now only points to the branching guide, state that:

- an assistant may run bootstrap only in a fresh linked worktree it created in the current session at the developer's request, following the branching guide;
- the exception never covers the primary checkout; scratch, test or temporary directories; repair of a missing or broken sourcebook; or redeployment of edited skill templates.

### Rules for the move

- **Nothing is lost.** Every statement removed from a phase guide is present in its new home, or was already there. Moved text keeps its wording except for cross-references and joins.
- **No condensing to fit.** No other wording is tightened to save characters. If a guide is still over budget after these moves, stop, record it here and ask the developer.
- **No new guide.** The existing migration guide takes the content.

### Lore change (needs the developer's approval)

`workflow-doc-source-of-truth` says "Planning owns maintenance detail, with migration-guide owning upgrade/migration instructions." Replace that sentence with:

> migration-guide owns maintenance detail (bootstrap behavior, the deployed Codex guard, the MCP launcher setting and schema versioning) together with upgrade/migration instructions; tool-reference keeps the exact bootstrap contract. The development guide carries only a short summary of quests, because campaigns neither capture nor triage them; planning owns the rest.

The lore's summary does not change. Approving this encounter for opening approves this exact lore edit.

## Rationale

The budget leaves room under MCP clients' response limits, and a guide over it must be fixed by planned work before a release, not by squeezing wording.

The sections chosen are the ones ordinary phase work does not need. Bootstrap internals, the Codex guard's parsing rules and schema handling matter during installation and upgrades, which is when someone already reads the migration guide. That guide repeats much of this text today, and the Tool Reference has the launcher order in full, so the move also removes copies that could drift apart. Quest fields and triage matter only to planning and to wanderers, and the campaign skill never captures or triages quests.

Keeping the shared rules in both phase guides preserves the design that ordinary work needs only one of them.

Alternatives rejected: cutting planning's copies of the campaign and coupling rules, because planning needs them when it assesses goals and archives campaigns; moving roadmap adoption, because it is a planning procedure; and creating a maintenance guide, because it would add a document for text that already has a natural home.

q001 asked for the exclusions. They are short, and the guides are where an agent with a procedural question looks.

## Plan

1. Before editing, list every statement in the sections above and where it will live. Use the list to check the result.
2. Edit `migration-guide.md`: add "Bootstrap and deployed guardrails" with the moved Bootstrap, launcher and Codex guard text, next to "Hook redeployment is separate from record migration". Merge the schema and boss compatibility statements that are missing. Update its Purpose to say it also owns this maintenance detail. Leave its stale release claims for the next encounter.
3. Edit `planning-workflow.md`: remove the moved sections, move the branch-name paragraph, add the Maintenance subsection and the exclusions, and fix cross-references such as "see Bootstrap below".
4. Edit `development-workflow.md`: shorten Quests, add the exclusions, and stop describing planning as the owner of maintenance detail.
5. Update what points at the moved content, in the same change:
   - "Go deeper" in both phase guides' disclosure ladder sends maintenance questions to the migration guide.
   - The matching step in `src/cac/core/templates/skills/{claude,codex}/world_manager/SKILL.md`. Only the templates are edited, never the deployed copies.
   - The migration guide's registered summary in `src/cac/core/docs.py`, and the description of the guides in the repository's `CLAUDE.md`.
   - `docs/CHANGELOG.md`, under Unreleased.
6. Apply the lore change with `lore_update`, passing the existing summary unchanged.
7. Tests:
   - Add both phase guides to `_WORKTREE_BOOTSTRAP_EXCEPTION` in `tests/core/test_skills.py`, pinning each exclusion.
   - Add a test in `tests/core/test_docs.py` that the migration guide has the new section and that the planning guide points to it.
   - The budget test is unchanged. It should stop warning. Making it fail before a release belongs to the next encounter.
8. Ask the developer to run `cac bootstrap init` in this checkout to deploy the edited world-manager templates, then check the deployed copies match. The assistant does not run it.

No CLI or MCP command, argument or result changes, so `tool-reference.md` needs no edit.

## Verification

- Both guides measure at or below 40,000 characters and the budget test gives no warning. Expected sizes are about 39,300 and 39,500.
- Every statement on the step 1 list is found in its stated home.
- Shared passages that both phase guides carry are still the same in both, apart from the differences this encounter makes on purpose.
- Every relative link and named section reference in the changed guides resolves.
- The exclusions tests fail if an exclusion is removed from either guide (checked by a temporary edit, then undone).
- `uv run pytest -q` passes from the repository root with no new skips, `uv run ruff check .` reports no errors and `uv run ruff format .` leaves no differences.
- After the developer redeploys, the deployed world-manager copies match the templates.

Limit: both guides end up only a few hundred characters under budget, so later additions can push them over again. The release gate in the next encounter will catch that before a release.

## Log

### Review - 2026-12-22T17:17:18Z - John Hoff

PASS-WITH-NOTES. Independent review against clean-tests-and-lint, cli-mcp-parity, console-best-practices (not applicable), skills-authored-only-in-templates and workflow-doc-source-of-truth found no unresolved conflict. Measured sizes match the encounter and the projected sizes are plausible. The restructuring is deliberate pre-release work that bars condensing and adds no new guide, keeps every removed statement in a named home, fixes the missing bootstrap exclusions (q001) with pinned tests, edits only skill templates and leaves deployment to the developer. Moving maintenance detail and shortening development's Quests copy depart from the current workflow-doc-source-of-truth text, so they depend on the developer explicitly approving the exact lore replacement when opening. Notes for execution: add a migration-guide route to workflow.md or record why not; reconcile the moved launcher and Codex guard text with the migration guide's existing 0.5.0 and hook sections; check that guide's unqualified "agents never run bootstrap" statements against the worktree exception; fix self-references in moved text and the "below" references in planning; and note that docs/CHANGELOG.md is at the repository root. Recommendation: PROCEED, because the notes are small, fit the plan's existing steps and do not change its design.

### Message - 2026-12-22T17:17:22Z - John Hoff

Responses to the review's notes, all to handle during execution:

1. Add a one-line Migration Guide route to `workflow.md`, covering upgrades, migration and maintenance detail.
2. Where the moved launcher and Codex guard text overlaps the migration guide's own "Upgrading from 0.4.0 to 0.5.0" and "Hook redeployment" sections, check that they agree and cross-reference them. The new section is the current rule; the release section stays as release history.
3. Correct that guide's unqualified statements that agents never run bootstrap, so they allow for the fresh-worktree exception.
4. Reword self-references in the moved text ("see the migration guide") and the "below" references left in planning.
5. "Orient and synchronize" keeps its short pointer in both guides; the exclusions are stated once per guide.
6. The request to open shows the exact lore replacement, including the quest exception.
7. `docs/CHANGELOG.md` and `CLAUDE.md` are at the repository root.

Unverified items: check `README.md` and `docs/QUICKSTART.md` for guide-ownership claims. The redeployed skill copies are committed with this encounter once the developer has run bootstrap.

### Opened - 2026-12-22T17:18:42Z - John Hoff

Developer approved opening, including the exact workflow-doc-source-of-truth replacement text.

### Message - 2026-12-22T17:24:35Z - John Hoff

Execution results. Everything is done except step 8, which waits for the developer to run `cac bootstrap init`.

**Sizes.** `planning-workflow.md` 44,041 to 39,520; `development-workflow.md` 41,115 to 39,454. The budget test no longer warns. `migration-guide.md` grew from 32,450 to 37,049, well under the 64,000 docs response budget. No other wording was tightened.

**Nothing lost.** A script compared every sentence of the three original guides with the new ones, instead of a list written by hand beforehand (step 1). Of 51 sentences removed from or changed in planning, 32 are verbatim in the migration guide; of 23 in development, 20 are verbatim in planning. The other 22 were mapped by hand: reworded pointers, the bootstrap sentence replaced by the fuller exclusions, and schema and boss compatibility rules the migration guide already states in its own words. "Reads never write" was the one compatibility rule missing there and was added.

**Shared passages.** The two guides share 19 headings. Before, "Purpose and authority" and "Reconciliation examples" differed; now "Quests" does too, on purpose. All relative links resolve, and the quoted section names exist.

**Exclusion tests.** Removing any one of the four exclusions from either guide makes its test fail (8 of 8). The files were restored byte for byte.

**Review notes.** `workflow.md` has a Migration Guide route. The 0.5.0 launcher notes agree with the moved text and point to it. Unqualified "agents never run bootstrap" statements now allow for the exception. Self-references and "below" references are fixed. The migration guide also said bootstrap never edits `world.md`, which is untrue since it stores `mcp_launcher`; it now says bootstrap never rewrites the stored version or migrates content.

**Beyond the plan.** `README.md` describes the migration guide, so its entry now mentions the maintenance detail. `docs/QUICKSTART.md` needed no change.

**Gates.** 2,151 tests pass with no skips and no warnings (three new cases), run as six parallel parts covering every collected test. `uv run ruff check .` is clean and `uv run ruff format` leaves no differences. The lore edit is applied with the approved text and an unchanged summary.

**Pending.** The deployed world-manager copies differ from their templates in both flavors, as expected until the developer redeploys. The other six deployed skills match.

### Message - 2026-12-22T17:26:18Z - John Hoff

Step 8: the developer ran `cac bootstrap init` in this checkout. It reported deploying only the two world-manager skills and left every other skill, setting, hook and registration as it was.

### Completed - 2026-12-22T17:28:36Z - John Hoff

Developer confirmed completion. Both phase guides are within budget, the exclusions are pinned, 2,151 tests pass, ruff is clean, and the deployed skills match their templates.
