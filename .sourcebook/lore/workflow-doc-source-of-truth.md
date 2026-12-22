---
assigned_regions:
- crypts-and-commits
assigned_to_world: false
created_by: John Hoff
created_on: '2026-07-28T03:52:44Z'
enabled: true
name: workflow-doc-source-of-truth
summary: 'planning-workflow.md and development-workflow.md own phase procedure; wanderer-guide.md
  owns wanderer setup, runs and integration; workflow.md routes. tool-reference.md
  owns MCP/CLI contracts. Each rule has a primary home; shared copies stay synchronized
  in the same substantive change. Review lifecycles, guards, connections and skill
  procedure against the owning guide and affected mirrors. The 40,000-character phase-guide
  budget is a release gate: write complete guidance, never condense to fit.'
updated_by: John Hoff
updated_on: '2026-12-22T17:32:53Z'
---

# Workflow Guides and Tool Reference Are the Framework's Source of Truth

Packaged documents under
`packages/crypts-and-commits/src/cac/core/templates/docs/` have distinct roles:

- `planning-workflow.md` owns static context, boss lifecycle/readiness,
  dependencies and roadmap adoption; rumor/quest/ruling record semantics and triage;
  priming, synchronization, numbering, collision checks and planning-side archival.
- `development-workflow.md` owns campaign lifecycle, selection and coupling,
  reconciliation, encounter lifecycle, approval gates, independent review,
  encounter handoffs and capture/execution procedure. The rule on actions not
  separately gated has its primary home here and a full matching copy in planning.
- `wanderer-guide.md` owns wanderer setup, the run procedure and its guardrails
  (authorization, stop conditions, cleanup, quest capture), and the branch and
  integration model (long-lived branch, one pull request per run, merge commits
  only); both wanderer skill templates mirror it. It mirrors quest numbering and
  the wanderer collision rule, whose primary homes stay in planning. Each phase
  guide carries a pointer to it plus two shared rules whose primary home is
  planning: wanderer definitions change through world-manager in a planning
  session or a campaign encounter, never during a run; and a wanderer pull
  request's effect on collision checks.
- `workflow.md` is a short task router, not the full procedural authority.
- `tool-reference.md` owns MCP/CLI names, arguments/options, result and identity
  shapes, errors and guards as surfaced by tools, budgets and continuation.

Shared rules are repeated so ordinary phase work needs one deep-guide retrieval.
Each rule has one primary home for authoring and reconciliation; every affected
mirror must change in the same substantive change. An accidentally divergent
mirror is a documentation defect: reconcile against the primary rule and the
implementation and correct all affected copies. Primary ownership does not
require readers to fetch both guides during ordinary work.

Each phase workflow guide has a 40,000-character budget. It is a hedge against
growing size and complexity that leaves headroom under MCP clients'
tool-response character limits, for the broadest client support; it does not
claim every client shares one limit. The budget is a release gate, not a
per-change limit: `tests/core/test_docs.py` names any guide over budget and its
size, as a warning in routine runs and as a failure when `CAC_RELEASE_GATE=1`,
which the pre-release `uv run nox` run sets. Work writes complete guidance without tightening
existing wording or compressing new text to fit, and a guide over budget is
brought back within it by deliberate, planned work before a release, never
inside an unrelated change. When the budget and deduplication conflict, prefer
complete, logically consistent phase guidance with consistent shared
duplication; do not extract a common-workflow guide merely to save characters.

Any substantive change must update its owning document and affected mirrors in
the same change, not as a follow-up:

- MCP/CLI behavior, names, arguments or results: tool-reference, plus the owning
  phase workflow when procedural meaning changes. CLI/MCP parity still applies.
- Core lifecycle transitions, guards, restrictions and cross-type connections:
  the owning phase workflow and mirrors, plus tool-reference when surfaced
  errors or result contracts change.
- Skill procedure, including all approval gates, independent review, disclosure,
  planning, branching and execution: the owning phase workflow and mirrors, or
  `wanderer-guide.md` for wanderer procedure. Skill text is authored only in
  packaged templates; the developer redeploys it.

For statements spanning phases, planning is primary for context, bosses, triage,
synchronization/numbering and collision checks; development is primary for
campaign/coupling/reconciliation, encounters, gates and capture. migration-guide
owns maintenance detail (bootstrap behavior, the deployed Codex guard, the MCP
launcher setting and schema versioning) together with upgrade/migration
instructions; tool-reference keeps the exact bootstrap contract. The development
guide carries only a short summary of quests, because campaigns neither capture
nor triage them; planning owns the rest.
The phase guides state that bootstrap is developer-run apart from the
fresh-linked-worktree exception (the assistant-created worktree described in
`cli-mcp-parity` and the Branching Guide), with its exclusions stated alongside
it, and state that agents run `cac index rebuild` (CLI only) after a branch
switch or a stale/missing index report.
The three separate encounter approvals remain fully stated in development and
inline in both campaign-manager templates; shared authorization exceptions never
waive the developer approvals required for context edits.

A substantive change makes an existing statement inaccurate; a typo correction
or internal refactor with no observable behavior change does not require a
procedural update. Both types of statement may change together, requiring both
procedural and contract updates.

When reviewing a Plan touching mcp/, cli/, core/ or a skill template, confirm
that the owning guides and affected mirrors are updated, or that the Plan
explicitly justifies why no update is needed. Missing updates are lore violations.
