---
archived: true
boss: b011-formal-planning-session-procedure
created_by: John Hoff
created_on: '2026-12-19T22:22:07Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b011; this session was run by hand against
    r017 as a worked example.'
  'on': '2026-12-19T22:36:43Z'
name: r017-formal-planning-session-procedure
origin: Developer (GM), raised on the bug-report branch after observing that every
  planning session so far has followed a different process.
resolution: 'Planning 2026-12-19: promoted to b011; this session was run by hand against
  r017 as a worked example.'
status: promoted
summary: 'Give world-planner a fixed, ordered planning-session procedure so every
  session follows the same steps: review main vs planning drift, triage all unarchived
  rulings, triage all rumors, archive completed work, review remaining bosses for
  readiness, then open a PR to main listing campaign-ready bosses without deleting
  the planning branch.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:56Z'
---

## Problem

Planning sessions run through the `world-planner` skill have no fixed procedure. Every session so far has performed a completely different process, so results, coverage and the shape of the resulting planning PR vary from session to session.

## Proposal

Have the world-planner skill drive a planning session through a formal, ordered set of steps:

1. **Review what changed since the last planning session.** Compare `main` (the merge target) with the current state of the planning branch, to inform both the developer and the agent's context about what has most recently happened in the repository. Usually this is a review of the campaigns completed since the last session (their postmortems and logs) and should not need to dive into source code.
2. **Triage every non-archived ruling.** Where possible, give each a resolution, take the appropriate action (canonize into lore/region/world changes, or note why none is needed), then archive it. The goal is to incorporate rulings into the larger sourcebook and to archive, and thereafter ignore, those that are not truly relevant.
3. **Triage every rumor.** Same process and goal: provide a resolution for every open rumor where possible (promote to a boss, dismiss with a reason, renumber collisions), and archive resolved ones.
4. **Archive all completed work**, including campaigns, encounters and bosses.
5. **Review all remaining bosses.** Identify areas needing clarification, double-check dependency chains, and try to answer open questions. By the end of this step there should be a clear picture of which bosses are ready to have campaigns created against them.
6. **Open a PR to `main`.** The description lists the bosses that are ideal candidates for campaigns. The planning branch must **not** be deleted after the merge.

## Notes

- Skill content changes go in the packaged templates only (`templates/skills/{claude,codex}/world_planner/SKILL.md`), and per `workflow-doc-source-of-truth` the procedure must also be reflected in `templates/docs/planning-workflow.md` (and any affected mirrors/branching-guide references).
- Step 6 interacts with the existing "planning changes go through a PR" practice and with whatever branch-deletion defaults the PR host applies; the procedure should state explicitly that the planning branch is long-lived and kept.
- Steps 2 and 3 say "where possible": items needing a developer decision that cannot be made in-session should stay open and be surfaced in the PR description rather than forced to a resolution.
