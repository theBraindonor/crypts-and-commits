---
archived: false
campaign: c014-quest-record-type
created_by: John Hoff
created_on: '2026-12-20T16:29:07Z'
depends_on:
- e001-quest-core
kind: scripted
name: e002-quest-interfaces
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T16:43:34Z'
---

## Requirements

Expose the core quest record type from e001 (`cac.core.quest`) through matching MCP tools and CLI commands, shipped together, for boss b015-quest-record-type. In the same change, add their contracts to `tool-reference.md`. Skill templates and the skill-procedure text in the phase guides stay out of scope (e003).

Governing rulings: `c014-e000-quest-numbering-like-rumors` (`qNNN` short references, renumber limited to open or dismissed quests), `c014-e000-quests-not-in-prime` (no prime tool change) and `c014-e000-quest-run-details` (optional `wanderer`, `run_commit` and `run_log`, unvalidated against other records). Also `c014-e001-phase-guide-cap-release-gate`: write documentation in full, and tighten no existing wording.

Surface, mirroring the rumor tools and commands one for one:

| Operation | MCP (`mcp/quest.py`) | CLI (`cli/quest.py`, `cac quest`) |
| --- | --- | --- |
| List | `quest_list(cursor=None, include_archived=False, status=None)` | `list [--cursor] [--include-archived] [--status]` |
| Read | `quest_get(name, cursor=None)` | `get NAME [--cursor]` |
| Create | `quest_create(name, body, summary, origin, wanderer=None, run_commit=None, run_log=None)` | `create NAME --summary/-s --origin/-o [--wanderer/-w] [--run-commit] [--run-log] [--body/-b \| --body-file]` |
| Update | `quest_update(name, body, summary, origin, wanderer=None, run_commit=None, run_log=None)` | `update NAME --summary/-s --origin/-o [--wanderer/-w] [--run-commit] [--run-log] [--body/-b \| --body-file]` |
| Promote | `quest_promote(name, boss, message=None)` | `promote NAME BOSS [--message/-m]` |
| Dismiss | `quest_dismiss(name, message)` | `dismiss NAME --message/-m` |
| Reopen | `quest_reopen(name, message)` | `reopen NAME --message/-m` |
| Archive | `quest_archive(name)` | `archive NAME` |
| Renumber | `quest_renumber(name, new_name)` | `renumber NAME NEW_NAME` |

Behavior and contracts:
1. **Thin wrappers.** Every tool and command calls straight into `cac.core.quest`, with no logic of its own. Each is decorated with `references.inputs("quest")` (create with `create=True`) so `qNNN` short references resolve, identities are attached and get results are budget-fitted with cursor continuation.
2. **Replace-together update.** Update keeps core's contract: body, summary, origin and all three run details are replaced together, so any run detail left out is cleared. The MCP description and CLI help both say so.
3. **MCP body.** MCP has no editor fallback, so `body` is required. The CLI accepts `--body`, `--body-file`, or an editor opened on the empty template (create) or the current body (update), exactly as `cac rumor` does.
4. **Results.**
   - MCP get and mutation results return `quest.get_payload` plus `identity`, the same as rumors. The renumber result reports the new name's identity.
   - List returns canonical names and parallel identities via `references.identity_page`, with cursor paging under the response budget.
   - The CLI `get` prints metadata, summary and body literally (`markup=False`, `print_body`). The CLI `list` prints the identities JSON line, the names and the next cursor, as `cac rumor list` does. Errors print literally and exit 1 through the same `_call` pattern.
5. **Registration.**
   - `mcp/server.py` `_TOOL_MODULES` gains `quest`.
   - `cli/app.py` registers `cac quest` with help "Capture and triage backlog quests offered by wanderers."
   - `tests/mcp/test_server.py::test_all_domain_tools_are_registered` lists the nine `quest_*` tools, and `test_domain_get_tools_accept_continuation_cursor` includes `quest_get`.
   - `tests/core/test_references.py::test_contract_footer_is_clean_and_tailored_per_domain` includes `quest`.
6. **Description accuracy** (`cli-mcp-parity`). Each MCP description and its CLI help agree on every fact, including statuses, guards, the replace-together update and the `run_commit` format. `quest_list`/`cac quest list` enumerate the quest statuses. Add a drift guard deriving the expected status names from `config.QUEST_STATUSES` for both the MCP description and the CLI `--status` help, never asserting prose. The existing whitespace guards (`tests/mcp/test_server.py`, `tests/cli/test_app.py`) must pass for every new tool and command.
7. **tool-reference.md** (owner of MCP/CLI contracts):
   - Add a full `## Quests` section after `## Rumors`: the operation table above, the storage locations, field rules (including the run details and `run_commit` validation), status transitions and guards, history, archive, renumber, result shapes and CLI literal output. Write it in full, mirroring the Rumors section's level of detail.
   - Add quest rows to the operation/input matrix: quest get/update/dismiss/reopen/archive, quest promote and quest renumber, plus quest in the create and list rows.
   - Add `quest` to the `get` list under "Response budgets and continuation".
   - Add quest to the "no boss, rumor or ruling deletion" sentence and to the sentence saying the qualified-encounter footer is not appended to boss, campaign or rumor tools.
   - Change no unrelated wording.
8. **Phase guides.** No change needed here. e001 already documented quest record semantics, transitions and numbering, and the guides route exact contracts to tool-reference. Skill procedure, such as who captures and triages quests, belongs to e003 with the skill templates.
9. **Prime.** Unchanged.

## Rationale

`cli-mcp-parity` requires every CLI command to have a matching MCP tool, and the reverse. e001 deliberately shipped core with no user-facing command so both interfaces could land together here. Mirroring the rumor wrappers one for one keeps the agent-facing surface predictable: an agent that knows `rumor_*` knows `quest_*`, with only the three run-detail arguments added.

`workflow-doc-source-of-truth` makes tool-reference the owner of the new names, arguments, results and guards, so the contract section lands in the same change. The phase guides need no update, because e001 already stated the record semantics in full and nothing procedural changes until the skills adopt quests in e003.

## Plan

1. **mcp/quest.py.** Model it on `mcp/rumor.py`: nine `@mcp.tool()` functions, each wrapped with `@references.inputs("quest")` (create with `create=True`), with docstrings that state the guards and the replace-together update, and a `_read_quest` helper returning `quest.get_payload`. Register it in `mcp/server.py`.
2. **cli/quest.py.** Model it on `cli/rumor.py`: a Typer app with nine commands using `reference_inputs("quest")`, `_call`, `resolve_body_input`, `edit_markdown`, `print_body` and `markup=False` throughout. Create and update add `--wanderer/-w`, `--run-commit` and `--run-log` options, passed straight to core. Register it in `cli/app.py` as `quest`.
3. **Registration tests.** Update `tests/mcp/test_server.py` and `tests/core/test_references.py` as in requirement 5.
4. **Interface tests.** Add `tests/mcp/test_quest.py` and `tests/cli/test_quest.py`, modeled on the rumor interface tests. Cover:
   - create, get and update with and without run details, including clearing on update and a `run_commit` validation error surfacing
   - the full lifecycle through `qNNN` short references and `bNNN` boss references
   - list paging, identities and the status filter
   - get continuation for long bodies
   - invalid inputs raising (MCP) or exiting 1 with the literal message (CLI) without writes
   - CLI editor fallback and the `--body`/`--body-file` conflict
   - literal output of bracketed text
   - renumber reporting the new identity
   - the `config.QUEST_STATUSES` drift guards from requirement 6
5. **tool-reference.md.** Make the edits in requirement 7.
6. **checks.** From the repository root, run `uv run pytest -q`, `uv run ruff check .` and `uv run ruff format .`. Fix failures at their cause. The phase-guide size warning from e001 is expected; no other warning or failure is acceptable.

## Verification

- `uv run pytest -q` passes with no new skips. That includes the server registration test with all nine `quest_*` tools, the MCP and CLI whitespace guards, the new status drift guards and the new interface tests. The only warning is the expected planning-workflow size warning.
- `uv run ruff check .` reports zero errors, and `uv run ruff format .` produces no diff.
- `cac quest -h` lists list, get, create, update, promote, dismiss, reopen, archive and renumber. The MCP tool list contains the matching nine `quest_*` tools.
- With a throwaway project in the test fixtures, `quest_create` and `cac quest create` with run details, then `quest_get q001`, return the same metadata. A lifecycle run through promote, reopen, dismiss, archive and renumber behaves identically on both surfaces.
- `tool-reference.md` has a full `## Quests` section, quest rows in the operation/input matrix and quest in the get-budget list. Each MCP description agrees with its CLI help and with tool-reference on every stated fact.
- `prime.py` and the skill templates are unchanged.

## Log

### Review - 2026-12-20T16:33:39Z - John Hoff

Independent review: PASS-WITH-NOTES. The plan adds nine quest_* MCP tools and nine cac quest commands as thin wrappers over cac.core.quest, mirroring the rumor surface. It honors:
- cli-mcp-parity: one-for-one surface, required MCP body, shared identity_page paging and get continuation, _TOOL_MODULES and registration-test updates, a config.QUEST_STATUSES status drift guard for both MCP and CLI, and the whitespace guards.
- console-best-practices: literal markup=False output of metadata, summary, body and errors, with a bracketed-text test.
- workflow-doc-source-of-truth: a full tool-reference Quests section plus matrix, budget, deletion and footer updates, and an explicit justification for leaving the phase guides alone.
- clean-tests-and-lint: a full pytest and ruff gate.
Skill templates are untouched.

Notes:
(a) The workflow-doc-source-of-truth lore still describes the 40k phase-guide cap as test-enforced, while ruling c014-e001-phase-guide-cap-release-gate makes it a warning and release gate. Planning should canonize that ruling. e002 changes no phase guide.
(b) During implementation, search tool-reference for any other domain lists that name rumor but not quest, and add quest to them as accuracy fixes.

Recommendation: PROCEED. Every applicable lore item is honored and each targeted tool-reference anchor exists; the notes are small follow-ups, not plan defects.

### Message - 2026-12-20T16:41:03Z - John Hoff

Execution notes:
1. Added mcp/quest.py (nine quest_* tools) and cli/quest.py (nine cac quest commands), each a thin wrapper over cac.core.quest with references.inputs("quest"). They are registered in mcp/server.py and cli/app.py, and the server and footer registration tests are updated.
2. Tests:
   - new tests/mcp/test_quest.py (9 tests) and tests/cli/test_quest.py (10 tests);
   - status drift guards derived from config.QUEST_STATUSES for the quest_list description and the cac quest list --status help;
   - a CLI/MCP same-record check, editor fallback, the body-option conflict, literal bracketed output, and run_commit errors exiting literally without writes.
3. tool-reference.md:
   - a full Quests section after Rumors;
   - quest rows in the operation/input matrix, and quest added to the create and list rows;
   - quest added to the get-budget list, the "no deletion" sentence and the qualified-encounter footer sentence.
   Reviewer note (b): every remaining "rumor" mention in tool-reference is rumor-specific, so no other domain list needed quest. tool-reference is now 47,318 characters, within the 64,000 docs response budget (test_boss_docs passes).
4. Checks: `uv run pytest -q` reports 1938 passed with 1 warning (the expected planning-workflow size warning); ruff check is clean; ruff format reports 437 files unchanged. Phase guides, prime.py and the skill templates are unchanged.

### Completed - 2026-12-20T16:43:34Z - John Hoff

Verified and confirmed by the developer: nine quest_* MCP tools and matching cac quest commands, registration, interface tests with status drift guards, and the tool-reference Quests contract. pytest reports 1938 passed with 1 expected gate warning; ruff is clean.
