---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:03:15Z'
depends_on: []
kind: scripted
name: e001-quest-core
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T16:27:47Z'
---

## Requirements

Add the core `quest` sourcebook record type for boss b015-quest-record-type. In the same change, update every document and existing tool description that core makes inaccurate. Quests are backlog findings offered by wanderers. They are distinct from rumors, which the GM logs during campaigns, but they follow the rumor model closely.

Out of scope here: the new `quest_*` MCP tools and `cac quest` CLI commands, along with their `tool-reference.md` contracts (e002); and skill-template changes, with the skill-procedure text that goes with them (e003).

Governing rulings, all recorded:
- `c014-e000-quest-numbering-like-rumors`: `qNNN-slug` names, `qNNN` short references, numbers never allocated by core, renumber limited to open or dismissed quests.
- `c014-e000-quests-not-in-prime`: no prime change.
- `c014-e000-quest-run-details`: origin stays required free text, with no validated wanderer link. Optional run details are `wanderer` (free text, unvalidated), `run_commit` (format-validated git hash) and a free-text run-log reference. The log itself belongs to b016.
- `c014-e001-phase-guide-cap-release-gate`: the 40,000-character phase-guide cap is a hedge against complexity and size, not a technical limit, and is moving from a hard per-change limit to a release gate. Guide updates are written in full with no attempt to stay under it, existing wording is never tightened to make room, and the per-guide cap test warns instead of failing until planning designs the gate.

Behavior:
1. **Storage.** Live quests live in `quests/<name>.md` and archived ones in `archive/quests/<name>.md`, under the sourcebook directory. They are YAML-frontmatter markdown, seeded from a new packaged template `templates/sourcebook/quest.md`. Frontmatter: `name`, `summary`, `origin`, `wanderer: null`, `run_commit: null`, `run_log: null`, `status: open`, `boss: null`, `resolution: null`, `history: []`, `archived: false`, plus the standard created/updated stamps.
2. **Statuses.** `QUEST_STATUSES = ("open", "promoted", "dismissed")`, with default `open`.
3. **Fields.**
   - `summary` is required, nonblank and at most 500 characters, using the shared summary helper.
   - `origin` is required and nonblank.
   - The body is required text.
   - `wanderer` and `run_log` are optional. Each is `None` or nonblank text.
   - `run_commit` is optional: `None`, or a hex string of 7-64 characters, matched case-insensitively and stored lowercase. This deliberately simple range covers abbreviated and full SHA-1 and SHA-256 hashes. It is not checked against the repository.
4. **Lifecycle**, mirroring `core/rumor.py`:
   - **create:** a literal name that is valid and unused live or archived. Validate the whole inventory first.
   - **update:** open and unarchived only. Replaces body, summary, origin, wanderer, run_commit and run_log together, so omitting an optional run field clears it, matching rumor update's replace-together contract.
   - **promote:** open only. Links the quest to an existing unarchived, unassigned `proposed`/`available` boss, resolved through short references in core. Writes only the quest, never the boss. Many quests may share one boss. The optional message is stored as the resolution.
   - **dismiss:** open only. The reason is required.
   - **reopen:** promoted or dismissed and unarchived. The message is required. Clears `boss` and `resolution`.
   - Every transition appends `{action, message, by, on}` to `history`.
   - **archive:** promoted or dismissed only. Moves the record to `archive/quests/` under `Recovery`.
   - **renumber:** live open or dismissed only. Promoted quests are refused with a "number settled, reopen first" error. The new name must be unused, and the rename runs under `Recovery`.
   - There is no delete.
5. **Load integrity.** Mirror rumor `_load`:
   - The stored name must match, and the status must be valid.
   - The archive flag must match the location.
   - `boss` must be a nonblank string exactly when the status is `promoted`.
   - `history` must be well formed.
   - New: the run fields must be valid types, and a non-null `run_commit` must match the pattern.
   
   Anything malformed raises `QuestError`.
6. **Errors.** `QuestError(ValueError)`, `QuestNotFoundError(FileNotFoundError)` and `QuestAlreadyExistsError(FileExistsError)`.
7. **Payload.** `get_payload` returns metadata, summary, a budget-fitted body with continuation, and identity, as rumors do.
8. **Core registration.**
   - `config.py`: `QUEST_DIR_NAME = "quests"`, `QUEST_STATUSES`, `DEFAULT_QUEST_STATUS`, `SEARCH_INDEX_OBJECT_TYPE_QUEST = "quest"` added to `SEARCH_INDEX_OBJECT_TYPES`, a `RUN_COMMIT_PATTERN`, and `q` added to `SHORT_REFERENCE_PATTERN` and `NUMBERED_NAME_PATTERN`.
   - `references.py`: `_PREFIXES["quest"] = "q"`, `_SYNTAX["quest"] = "qNNN"`, the quest directory in `Inventory.names`, `QuestNotFoundError` in the not-found map, and the module docstring's input matrix.
   - `search_index.py`: `_reindex_quests` and `_quest_text`, covering summary, origin, wanderer, run_commit, run_log and body. Also the live/archive path classification and single-record reindex for quest paths.
   - `index_snapshot.py`: the `quests` and `archive/quests` directories in the content snapshot.
   - Do not touch `prime.py`.
   - Widening the prefix classes to `[bcerq]` must leave every other domain's name validation and reference resolution unchanged. A `qNNN` reference never resolves as another domain, and existing `bNNN`/`cNNN`/`eNNN`/`rNNN` behavior is unchanged.
9. **Existing `index_search` surface** (`cli-mcp-parity`, description accuracy). Adding the `quest` object type changes the existing `index_search` MCP tool and `cac index search` command. In this same change:
   - update the MCP docstring (`mcp/index.py`) and CLI option help and docstring (`cli/index.py`) so both list `quest` among the object types and state that quest summary, origin, run details and body are searchable;
   - make sure a drift-guard test derives those object-type names from `config.SEARCH_INDEX_OBJECT_TYPES` in `tests/mcp/test_index.py` and `tests/cli/test_index.py`, extending or adding one as needed. It must not hard-code or assert prose wording.
10. **Owning documents** (`workflow-doc-source-of-truth`), all in this same change:
   - `templates/docs/planning-workflow.md` (primary for record semantics and triage): add a complete **Quests** section next to the Rumors section, written as normal, full guide text rather than a squeezed delta. Cover:
     - the record and its purpose: offered by wanderers, distinct from rumors the GM logs during campaigns
     - statuses and transitions, editable only while open, promotion recorded only on the quest, and many quests sharing a boss
     - no delete, and archival
     - renumbering limited to open or dismissed quests, with promoted numbers settled
     - the run-detail fields and their validation, with the run log owned by the future wanderer record
     - that quests are not in prime and never affect bosses, candidates or campaign lifecycle
     
     Also update the domain-model status table, the numbering section (`qNNN` allocated by skills; collisions renumbered on planning) and any list of search object types or short-reference syntaxes.
   - `templates/docs/development-workflow.md`: mirror the same statements in full, matching the primary text: the domain-model status table, a Quests section next to its Rumors section, and the numbering section.
   - `templates/docs/tool-reference.md`: add `qNNN` (quest) to the short-reference syntax list, and `quest` to `index_search`'s object types and searchable-field description. Quest tool contracts are left to e002, because those tools don't exist until then.
   - Not changed here, with reasons: skill-procedure text such as who captures and triages quests during planning sessions, and the docs registry summaries in `core/docs.py`. Both describe skill procedure that changes with the e003 skill templates, and stay accurate until then because no skill handles quests yet. `migration-guide.md` and `branching-guide.md` need no update, because quests are an additive record directory that needs no migration step and no branch procedure.
   - **Character cap**, per `c014-e001-phase-guide-cap-release-gate`: write the guide text in full with no attempt to stay under 40,000 characters, and do not tighten, condense or remove any existing wording. In `tests/core/test_docs.py`, change `test_workflows_leave_contracts_to_tool_reference_with_headroom` as follows:
     - keep its `(tool-reference.md)` assertion as a hard assertion;
     - replace its `len(body) <= 40_000` assertion with a `warnings.warn` (`UserWarning`) when a guide exceeds 40,000 characters, naming the guide, its length and the ruling.
     
     The 40,000 value stays a named constant so the planning-designed release gate can reuse it. The test is not removed, skipped or loosened beyond this. The developer explicitly approved this through the ruling, which satisfies `clean-tests-and-lint`'s approval requirement.
   - **Lore text mismatch:** `workflow-doc-source-of-truth` still says the cap is "enforced per guide by `tests/core/test_docs.py`". Once e001 lands, the cap is reported per guide by that test but enforced at release. The developer ruling governs that change. Canonizing it into the lore, together with the release-gate design, belongs to world-planner in the next planning session, not to this encounter.
11. **No schema version bump.** This is an additive record directory, like rumors and rulings.

## Rationale

b015 requires a distinct quest type, not a rumor subtype, as a prerequisite for b016 (wanderers) and b017 (the mutation-testing wanderer). Mirroring the proven rumor implementation keeps triage semantics identical for world-planner, which limits new design surface to the run-detail fields the developer asked for. Core goes first because all logic lives in `core/` and both e002 wrappers depend on it.

The first review rejected an earlier draft for deferring owning-document updates and ignoring the `index_search` surface change. Per `workflow-doc-source-of-truth`, every statement core makes inaccurate (record semantics, numbering, short references, search object types) is updated here in the same change. Per `cli-mcp-parity`, the existing `index_search` descriptions and drift guards follow the new object type. Only content tied to surfaces that don't exist yet (the quest tools in e002, quest skill procedure in e003) is left to those encounters, each with its stated reason.

`planning-workflow.md` is already at about 39,090 of 40,000 characters, so complete quest guidance will push it over. The developer ruled that the cap is a hedge, not a technical limit, and that guidance must be complete rather than squeezed. That matches the lore's own preference for complete guidance over deduplication. Converting the per-change assertion to a visible warning keeps routine runs green without hiding the overage, and leaves the release-gate design to planning, as the ruling directs.

The core is a separate module (`core/quest.py`) rather than a shared rumor/quest engine. That avoids refactoring shipped rumor code inside this campaign; any later consolidation can be captured as a rumor.

## Plan

1. **config.** Add the constants from requirement 8 to `src/cac/core/config.py`. Extend the short-reference and numbered-name character classes to `[bcerq]`.
2. **template.** Add `src/cac/core/templates/sourcebook/quest.md` with the frontmatter from requirement 1 and an empty body, alongside `rumor.md`. It is inside the packaged `templates/sourcebook` subpackage, so it ships in the wheel.
3. **core/quest.py.** Implement it by following `core/rumor.py`: `validate_name`, `quest_dir`, `_locations`, `quest_path`, `list_quests(include_archived, status)` with live/archive overlap detection, `_load`, `read_metadata`, `template_body`, `create_quest`, `update_quest`, `promote`, `dismiss`, `reopen`, `archive_quest`, `renumber` and `get_payload`. Add `_run_fields` validation. `create_quest` and `update_quest` take `wanderer`, `run_commit` and `run_log`, each `str | None = None`. Reuse `frontmatter_utils`, `boss._safe_path`, `budget` and `Recovery` as rumor does.
4. **references.py.** Register the quest domain as in requirement 8, and update the input-matrix docstring.
5. **search_index.py and index_snapshot.py.** Add quest reindexing, the text builder, path classification and snapshot directories, mirroring the rumor branches.
6. **index_search descriptions.** Update `src/cac/mcp/index.py` and `src/cac/cli/index.py` as in requirement 9. Check the existing drift guards in `tests/mcp/test_index.py` and `tests/cli/test_index.py`, and extend them or add config-derived ones.
7. **cap test.** In `tests/core/test_docs.py`, convert the 40,000-character assertion into a named-constant `UserWarning` that cites `c014-e001-phase-guide-cap-release-gate`, keeping the `(tool-reference.md)` assertion. Make sure no pytest `filterwarnings = error` setting turns it back into a failure.
8. **documents.** Write the full Quests sections and the related updates in `planning-workflow.md` (primary), `development-workflow.md` (mirror) and `tool-reference.md`, as in requirement 10. Compare each mirrored statement with its primary. Do not edit any unrelated existing wording. Record the resulting guide character counts in an encounter message.
9. **tests.**
   - Add `packages/crypts-and-commits/tests/core/test_quest.py`, modeled on `tests/core/test_rumor.py`. Cover:
     - create/get/list, with status filter and archive inclusion
     - the duplicate and invalid-name guards
     - the update replace-together contract, including clearing run fields
     - `run_commit` validation: accept 7-, 40- and 64-character hashes and mixed case stored lowercase; reject non-hex, 6 and 65 characters
     - blank `wanderer`/`run_log` rejected
     - promote: success, short-ref boss resolution, the guards for assigned/vanquished/withdrawn/archived bosses, and the boss file byte-identical afterwards
     - dismiss and reopen, with required messages
     - the history entries
     - archive: only from promoted or dismissed, with archived records readable by name and `qNNN`
     - renumber: guards and success, including refusing promoted quests
     - load-integrity errors for tampered metadata, written in the test fixture's temporary sourcebook as the rumor tests do
   - Extend `tests/core/test_references.py`:
     - `qNNN` resolution and ambiguity
     - a regression test showing `bNNN`/`cNNN`/`eNNN`/`rNNN` resolution and numbered-name parsing are unchanged
     - `q001` never resolving for another domain
   - Extend `tests/core/test_search_index.py` and `tests/core/test_index_snapshot.py`: quest indexing, search by run fields and the `quest` object-type filter, archival row movement, and snapshot freshness after quest writes.
10. **checks.** From the repository root, run `uv run pytest -q`, `uv run ruff check .` and `uv run ruff format .`. Fix any failure at its cause, inside or outside `tests/core/`.

## Verification

- `uv run pytest -q` passes with no new skips, including the MCP/CLI whitespace guards and the index drift guards. Any guide over 40,000 characters shows up as a warning naming the guide and the ruling, not as a failure.
- `uv run ruff check .` reports zero errors, and `uv run ruff format .` produces no diff.
- `cac.core.quest` exposes create, update, promote, dismiss, reopen, archive, renumber, list and get. There is no delete function.
- `config.SEARCH_INDEX_OBJECT_TYPES` includes `quest`. `index_search` with `object_type="quest"` works over MCP and the CLI, and both describe it consistently.
- `qNNN` resolves through `references.Inventory`, and the other domains' references are unchanged.
- `prime.py` is unchanged.
- `planning-workflow.md`, `development-workflow.md` and `tool-reference.md` describe quest semantics, `qNNN` and the `quest` search type consistently and completely. `git diff` shows no removed or reworded existing guide text beyond the statements quests make inaccurate (the status table, numbering and search-type lists).
- The diff adds no `quest_*` MCP tool, no `cac quest` command and no skill-template change.

## Log

### Review - 2026-12-20T16:14:44Z - John Hoff

Independent review (second pass, after the first pass's REJECT/REVISE): PASS-WITH-NOTES. The plan is consistent with all five applicable lore items.
- clean-tests-and-lint: the full pytest and ruff gate is required. The one weakened test, the 40,000-character guide cap changed from a hard assertion to a UserWarning, is explicitly approved by ruling c014-e001-phase-guide-cap-release-gate. Its (tool-reference.md) assertion stays hard, and no filterwarnings setting promotes the warning.
- cli-mcp-parity: no command surface is added (deferred to e002). The changed index_search MCP and CLI descriptions are updated together with config-derived drift guards, and tool-reference is updated to match.
- workflow-doc-source-of-truth: quest semantics, numbering and short references are written in full into planning-workflow (primary), development-workflow (mirror) and tool-reference. Each omission has a stated reason. The lore's "enforced per guide" wording is left for planning to canonize under the ruling.
- console-best-practices and skills-authored-only-in-templates: no new console output and no skill edits.

Notes:
1. e003 should explicitly take on branching-guide text (and the migration-guide numbering row) for quest cross-branch collisions and renumbering on planning, mirroring the existing rumor procedure.
2. The CLAUDE.md and world-summary lists of numbered and short-reference syntaxes will be stale and are worth a later planning update.
3. Confirm during execution that no other prose lists the reference syntaxes or search object types.

Recommendation: PROCEED. Every applicable lore item is honored, the one approval-sensitive change is covered by a recorded developer ruling, and the notes concern later encounters and non-owning documents, not defects in this plan.

### Message - 2026-12-20T16:26:45Z - John Hoff

Execution notes:
1. Guide sizes after the full quest text:
   - planning-workflow.md: 41,298 characters (was 39,090). Over the 40,000 release gate, so it now raises the UserWarning per ruling c014-e001-phase-guide-cap-release-gate.
   - development-workflow.md: 38,310 characters.
   - tool-reference.md: not under the phase-guide cap.
   No existing wording was tightened. The only removed or reworded guide lines are statements quests made inaccurate: "Rumors are never touched" became "Rumors and quests are never touched" in both guides; the numbering lead-in in both guides; and in tool-reference, the short-reference list, the search-type paragraph and the freshness inventory, which now also states that an index built before quests were indexed reports stale once any quest exists.
2. Edge case from widening the prefix classes to [bcerq] (deviation from "other domains unchanged", recorded for transparency):
   - Bare names shaped exactly like a quest short ref (for example `q001`, with no slug) are now read as a quest short ref by other domains' selectors. Looking one up in another domain fails with "not a positive <domain> short ref" instead of a domain not-found error, which is the existing behavior for `r001`, `b001` and the rest.
   - Exact canonical names still win, so existing records named `q001` or `q001-slug` in any domain stay reachable (covered by test_quest_shaped_names_in_other_domains_stay_reachable).
   - Slugged numbered names in other domains (`b001-x` and so on) are unaffected (covered by test_quest_prefix_leaves_other_domains_unchanged).
3. The existing config-derived drift guards (tests/mcp/test_index.py, tests/cli/test_index.py) caught the missing `quest` in the index_search help before the descriptions were updated. No new drift guard was needed.
4. Reviewer note 3: no other code prose lists the reference syntaxes or search object types. The remaining `rNNN` mentions are in the skill templates (e003). The tool-reference per-domain tool tables (the get list, the selector/argument tables and the rumor contract section) gain quest entries in e002 alongside the tools.
5. Checks: `uv run pytest -q` reports 1918 passed with 1 warning (the planning-workflow gate warning); ruff check is clean; ruff format reports 432 files already formatted; prime.py is unchanged.

### Completed - 2026-12-20T16:27:47Z - John Hoff

Verified and confirmed by the developer: core quest record type, registrations, index_search descriptions, cap-test warning per ruling c014-e001-phase-guide-cap-release-gate, and the full guide updates. pytest reports 1918 passed with 1 expected gate warning; ruff check and ruff format are clean.
