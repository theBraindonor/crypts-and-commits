---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:56:16Z'
depends_on: []
kind: scripted
name: e003-claude-worktree-guidance
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T05:22:00Z'
---

## Requirements

Document the verified Git worktree creation procedure from the e001 Codex spike and the e002 Claude Code spike. This is the exact steps a Claude Code assistant takes when the developer asks it to create a worktree, plus the Claude-side bootstrap permission those steps need. Add the client-neutral creation procedure to the packaged guides, a Claude Code setup subsection, and the Claude skill and instruction changes.

Scope is creation only. Work after creation is deferred to the planned wanderer goals (b015, b016, b017):
- how a long-running worktree branch is used
- its PR flow into the merge target and its pulls from it
- any reduced-approval or autonomous operation

Scope is also Claude-only for skill templates and bootstrap permission. The Codex skill templates, the Codex setup subsection, AGENTS.md and any Codex bootstrap permission change belong to e004, which the developer drafts in Codex.

Bootstrap permission change, as the developer decided: a Claude Code assistant may run `cac bootstrap init` only in a fresh linked Git worktree it created in the current session at the developer's request, from that worktree's root, after `uv sync --locked`. Bootstrap stays developer-only in every other case:
- the primary checkout
- scratch, test or temporary directories that are not such a worktree
- repairing a missing or broken `.sourcebook`
- redeploying edited skill templates

## Rationale

Both spikes showed that a fresh worktree needs bootstrap before a client gets CAC over MCP, because `.mcp.json` and `.codex/config.toml` are ignored by Git. The CLI works without bootstrap. In a new worktree, bootstrap only writes those ignored client registrations and redeploys framework-owned skill copies from the installed templates. It can't create or overwrite records, because `.sourcebook` and `world.md` are tracked and already present. Requiring the developer for every new worktree blocks the b014 goal of agent-driven setup without a protective benefit.

The Claude Code spike also showed that the package-manager launcher (`uv run cac-mcp`) resolves from the session root. The committed `.claude/settings.json` enables the server without an approval prompt, so a new session started in the worktree is the only client step. Codex differs (hook trust, sandbox access, `safe.directory`), which is why the Codex half is split into e004.

The developer ruled on the bootstrap exception, the client split and the creation-only scope:
- c013-e003-claude-agent-may-bootstrap-fresh-worktree
- c013-e003-split-worktree-guidance-by-client
- c013-e003-worktree-creation-steps-only

## Plan

Make every edit by matching the target text, not line numbers.

1. Branching guide (`packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md`), section "Independent clones, worktrees and indexes": add a client-neutral "Create a worktree" procedure:
   1. `git worktree add -b NAME PATH BASE` from the base the developer names.
   2. `uv sync --locked` from the worktree root, and confirm the interpreter is the worktree's own `.venv`.
   3. `cac bootstrap init` from the worktree root, under the permission rule stated there with all of its limits.
   4. `cac index rebuild`, then `cac index status`.
   5. Start a new client session rooted at the worktree.
   6. Verify isolation from checkout-local evidence, such as a record or status that differs between checkouts, not identical shared text.

   Then add a "Claude Code" subsection:
   - no per-worktree MCP setup beyond bootstrap
   - no approval prompt when the committed `.claude/settings.json` enables the server
   - an existing session keeps its original checkout's server, so a new session in the worktree is required

   Keep the section's existing paragraph on independent checkouts (one open campaign per checkout) as the statement of how worktrees fit the workflow. Do not add guidance on long-running branches, PR flow or work after creation. Note that Codex setup is documented separately. Don't add a Codex subsection in e003.
2. Phase guides: find each statement that bootstrap is developer-only and rewrite it to say the developer runs it, except for the narrow Claude Code worktree-creation exception, pointing to the branching guide.
   - `development-workflow.md` (primary for gates):
     - the opening reading note: "Bootstrap is developer-only; agents run `cac index rebuild` ..."
     - "Orient and synchronize": "Bootstrap is developer-only. After switching branches ..."
   - `planning-workflow.md`:
     - the matching opening reading note
     - the matching orientation sentence
     - the "Developer-only maintenance" > "Bootstrap" sentence "Only the developer runs it; it is never exposed over MCP."

   Keep both guides at or under 40,000 characters. planning-workflow is about 39,100 now, so the planning edits must be net-short. Search `tool-reference.md` and `workflow.md` for bootstrap-permission statements and update any that conflict. Add a route to the worktree section in `workflow.md` if it fits the router.
3. Migration guide: in "Targeted instruction mapping", add how a project adopting this release updates the "never run bootstrap" rule in a user-owned CLAUDE.md to the worktree exception and its limits. Bootstrap never rewrites CLAUDE.md.
4. Claude skill templates only (`packages/crypts-and-commits/src/cac/core/templates/skills/claude/`):
   - campaign_manager/SKILL.md: replace the blanket bootstrap prohibition ("Missing bootstrap is developer-only: never run bootstrap ...") with the exception and its limits, and add a concise worktree creation step list that points to the branching guide.
   - world_manager/SKILL.md: keep "missing bootstrap is developer action" and add that worktree creation is the only agent-run case. The bootstrap sentences are "stop and ask the developer to run `cac bootstrap init` themselves. Never run ...".
   - world_planner/SKILL.md: same as world_manager. The bootstrap sentences are "Missing bootstrap requires developer action: never run bootstrap ..." and "Bootstrap redeployment is developer-only ...".

   Keep the three encounter approvals and every other gate unchanged. Do not touch `templates/skills/codex/**` or the deployed `.claude/skills/` and `.agents/skills/` copies.
5. Repository CLAUDE.md (root): update every statement that the assistant never runs bootstrap so each carries the same narrow worktree exception and limits:
   - the guardrail section's opening paragraph ("bootstrap developer-only")
   - "`cac bootstrap init` is invoked by the **developer only** ..."
   - the Agent skills description of world-manager ("Never calls `bootstrap`")
   - any other occurrence found by searching the file for "bootstrap"

   Developer-only redeploy of edited templates stays as stated. Add a short worktree note on CodeGraph setup, as campaign tactic 3 places it here: run `codegraph init` in the new worktree, and the user-scoped CodeGraph MCP server resolves the session root's `.codegraph`. Do not edit AGENTS.md.
6. CLI text check: search `packages/crypts-and-commits/src/cac/cli/bootstrap.py` and `src/cac/core/bootstrap.py` help text and docstrings for developer-only wording. Leave such wording unchanged. The command describes itself for every client and every project, where developer-run remains the default rule; the Claude exception lives in the Claude skills, the guides and CLAUDE.md. Record what was found in the encounter log.
7. Tests: extend `tests/core/test_skills.py` required phrases so the Claude campaign-manager template asserts the worktree exception wording, without asserting it for Codex. Rely on the existing `tests/core/test_docs.py` 40,000-character check for the phase guides.
8. After the template edits, ask the developer to redeploy into this repository with `cac bootstrap init`. That's the developer-only redeploy, not the worktree exception.

Records that become stale, deferred to ruling triage. These still state the blanket prohibition after e003, and e003 does not edit them:
- lore `workflow-doc-source-of-truth` ("The phase guides retain the prohibition on agent-run bootstrap")
- lore `cli-mcp-parity` ("the assistant must never run it, over CLI or MCP ... including scratch and test directories")
- lore `skills-authored-only-in-templates` (redeploy follows "the same developer-only invocation rule that already applies to bootstrap as a whole")
- the world summary's Guardrail section

Lore and world changes need developer approval and belong to world-planner's planning-branch triage of ruling c013-e003-claude-agent-may-bootstrap-fresh-worktree, which can canonize the exception into them. Until then, the ruling is the authority for the exception, and the e003 guide changes are not a lore violation.

Intentional temporary divergence pending e004:
- The Codex campaign_manager, world_manager and world_planner templates, and AGENTS.md, keep the blanket prohibition.
- The shared guides state the exception as Claude Code-only.

## Verification

- `uv run pytest -q` passes, `uv run ruff check .` is clean and `uv run ruff format --check .` reports no changes.
- Each phase guide is at or under 40,000 characters.
- `git diff --stat` shows no changes under `templates/skills/codex/`, `.agents/`, `.claude/skills/` or AGENTS.md, and no changes to the CLI or core bootstrap source.
- Every bootstrap-permission statement in the files e003 edits describes the same exception with the same limits:
  - files: the Claude templates, the phase guides, the branching guide, the migration guide and the root CLAUDE.md
  - limits: a fresh linked worktree created in the current session at the developer's request; not the primary checkout, scratch, test or temporary directories; never repair or redeploy

  The stale lore and world records listed above are excluded and left for triage.
- The branching-guide procedure matches the commands and evidence recorded in e001 and e002.
- No guidance on work after creation was added.
- After the developer redeploys, the deployed `.claude/skills/` copies match the Claude templates.

## Log

### Review - 2026-12-20T05:14:54Z - John Hoff

REJECT (independent re-review): e003 conflicts with two applicable lore items. workflow-doc-source-of-truth says "the phase guides retain the prohibition on agent-run bootstrap", and cli-mcp-parity says "the assistant must never run it ... including scratch and test directories". Plan step 2 rewrites both phase guides, and steps 1, 4 and 5 add an agent-run bootstrap exception for fresh worktrees. The Plan discloses this and leaves the stale lore to triage of ruling c013-e003-claude-agent-may-bootstrap-fresh-worktree. That ruling is still recorded, though, and only canonization changes lore, so the lore governs this review. skills-authored-only-in-templates and clean-tests-and-lint are honored: the Plan edits templates only, the developer redeploys, and the Verification commands are correct. console-best-practices does not apply. Not verified: that the procedure matches the e001/e002 evidence, the "campaign tactic 3" CodeGraph placement, and whether a worktree bootstrap from a base with undeployed template edits amounts to an agent-run redeploy. Recommendation: resolve the lore conflict before opening. Either canonize the ruling's exception into workflow-doc-source-of-truth, cli-mcp-parity, skills-authored-only-in-templates and the world Guardrail on the planning branch first, or have the GM explicitly override this REJECT and record a ruling that names the two conflicting lore items and accepts their temporary staleness. Separately, tighten the exception so a worktree bootstrap cannot act as a redeploy of edited templates. Recommended action: REVISE. The work is sound and well bounded, but it cannot proceed as written while lore explicitly forbids agent-run bootstrap and requires the phase guides to keep that prohibition. Either landing the lore and world changes first through planning-branch ruling triage, or a logged GM override naming both conflicting lore items, removes the conflict without changing the Plan's substance. A small revision for the redeploy edge case is also advisable.

GM OVERRIDE: the developer (Game Master) explicitly overrode this REJECT. Reason: the agent-run bootstrap exception is the developer's own policy decision, recorded in ruling c013-e003-claude-agent-may-bootstrap-fresh-worktree. The conflicting lore items, workflow-doc-source-of-truth and cli-mcp-parity (and also skills-authored-only-in-templates and the world Guardrail), are knowingly left stale until that ruling is canonized in planning-branch triage. Override recorded in ruling c013-e003-gm-override-bootstrap-lore-conflict. The redeploy edge case is handled by a plan note logged after review.

### Message - 2026-12-20T05:15:05Z - John Hoff

Plan note on the redeploy edge case flagged in review. Bootstrap in a fresh worktree redeploys deployed skill copies from the templates of the cac installed in that checkout. If the base carries template edits that were never deployed, the worktree's deployed copies are refreshed as a side effect. Both spikes observed this: the stale campaign-manager copies were rewritten. For projects consuming CAC, the templates come from the installed package release, so this mostly arises when developing CAC itself. e003 accepts the refresh as part of worktree setup, not as the prohibited redeploy of edited templates. The prohibition still covers deliberately redeploying template edits into an existing checkout, which stays developer-only. Where it states the exception, the branching-guide procedure and the Claude campaign-manager template will say that the agent reports any tracked skill-copy changes bootstrap makes in the new worktree, rather than treating them as part of its own change.

### Opened - 2026-12-20T05:16:10Z - John Hoff

Developer approved opening e003 after GM override review.

### Message - 2026-12-20T05:21:05Z - John Hoff

Implementation complete, pending the developer redeploy.

Branching guide: added "### Create a worktree" under "Independent clones, worktrees and indexes", with:
- six steps: worktree add, environment install, bootstrap, index rebuild/status, new session, isolation check
- a note to report tracked skill-copy changes rather than adopt them
- the "Bootstrap exception (Claude Code)" paragraph with all four limits
- a "Claude Code" paragraph: relative launcher, no approval prompt when settings enable the server, a running session keeps its own checkout's server

The existing one-open-campaign-per-checkout paragraph is unchanged, and no post-creation guidance was added.

Phase guides: both opening notes now say "Bootstrap is developer-run, except Claude Code's fresh-worktree case in the branching guide", and both orientation sentences say "developer-run (worktree exception: branching guide)". In planning's Bootstrap maintenance section, "Only the developer runs it, bar the branching guide's Claude Code worktree exception". To keep planning net-short, two sentences duplicated elsewhere were removed: "world_set accepts any string, and bootstrap rejects an unsupported value", already stated as "An unsupported stored value stops bootstrap"; and the list of what bootstrap prints, which tool-reference owns. planning-workflow went from 39,119 to 39,108 characters; development-workflow is 36,063.

Tool reference:
- the parity paragraph now names the exception
- the heading is renamed "Bootstrap (developer-run)"
- "agents never run it" now carries the exception

workflow.md: added a Branching Guide route. Migration guide: added a Targeted instruction mapping row and updated the sample shared-guidance text.

Claude templates:
- campaign_manager: the intro now states the one exception, and a new "## Create a worktree" section has five steps and the limits.
- world_manager and world_planner: missing bootstrap stays developer action, and the only agent-run case points to campaign-manager.

world_planner's "Bootstrap redeployment is developer-only" is still accurate, so it is unchanged.

Root CLAUDE.md:
- the guardrail opening, the "developer only" paragraph, the mcp/ layout note and the world-manager skill line now carry the exception
- the CodeGraph worktree note sits in the "developer only" paragraph
- the redeploy sentence ("never the coding assistant") is still accurate and unchanged

AGENTS.md was not edited. Its Codex override ("never run cac bootstrap init") takes precedence over CLAUDE.md for Codex until e004.

Step 6 CLI text check: cli/bootstrap.py and core/bootstrap.py contain no developer-only or agent-prohibition wording, so nothing to change.

Tests: added test_claude_worktree_bootstrap_exception_is_stated in tests/core/test_skills.py. It covers the three Claude templates and the branching guide, and makes no Codex assertion.

Results:
- uv run pytest -q passed 1,843 tests.
- ruff check . was clean.
- ruff format --check initially flagged the new test, ruff format fixed it, and the recheck reported 420 files formatted.

There are no changes under templates/skills/codex, AGENTS.md or bootstrap source. The modified .claude/skills and .agents/skills campaign-manager copies predate this encounter (the developer's earlier redeploy) and were not edited. Removed a grep.exe.stackdump the agent's shell crash had created.

### Message - 2026-12-20T05:21:35Z - John Hoff

The developer redeployed with uv run cac bootstrap init in the primary checkout. It deployed the three .claude/skills copies, reported the three .agents/skills copies already up to date, and reported all registrations and the hook as current. Post-redeploy checks:
- All six deployed SKILL.md files are byte-identical to their templates. The Claude copies carry the worktree exception; the .agents (Codex) copies have no "Create a worktree" or "only agent-run bootstrap" text.
- git diff shows no changes under templates/skills/codex, AGENTS.md, src/cac/cli or core/bootstrap.py.
- The worktree procedure matches the e001/e002 evidence: git worktree add -b, uv sync --locked, bootstrap writing the ignored .mcp.json and .codex/config.toml, index rebuild with status fresh, a new session rooted in the worktree, and isolation proven by differing checkout-local records and the launch path. The Claude subsection's "no approval prompt" matches the e002 developer report.

All Verification items are met.

### Completed - 2026-12-20T05:22:00Z - John Hoff

Developer confirmed completion. The Claude-side worktree creation procedure and narrow bootstrap exception are now in the branching guide, the phase guides, the tool reference, the router, the migration guide, the three Claude skill templates and the root CLAUDE.md. The developer redeployed the templates and the deployed copies match. 1,843 tests passed and ruff is clean. The Codex half is deferred to e004. The stale lore and world records await planning triage of the c013-e003 rulings.
