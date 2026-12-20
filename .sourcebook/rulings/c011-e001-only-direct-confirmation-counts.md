---
archived: false
campaign: c011-planning-session-procedure
created_by: John Hoff
created_on: '2026-12-20T02:20:29Z'
encounter: e001-planning-session-procedure
history: []
name: c011-e001-only-direct-confirmation-counts
origin: Developer (GM), c011/e001 review notes, 2026-12-19
resolution: null
status: recorded
summary: 'Review note 5 settled: only a direct confirmation authorizes a planning
  step. A developer request for an ad-hoc planning task, or any reply other than a
  plain yes (feedback, changes, a different request), is not a go-ahead: the agent
  updates that step''s proposed plan, presents it again, and asks for confirmation
  again.'
updated_by: John Hoff
updated_on: '2026-12-20T02:20:29Z'
---

## Decision

Only a **direct confirmation** of the presented step authorizes it. Anything else the developer says in response — feedback, an amendment, a different or additional request, including asking for a specific ad-hoc planning task such as "capture a goal for X" — is treated as a required change to the step: the agent updates the step's proposed plan, presents the revised plan, and asks for confirmation again before applying anything (including synchronizing the planning branch).

## Context

The e001 independent review (note 5) asked whether a developer-requested ad-hoc planning task counts as confirmation. The agent proposed that it count as a go-ahead for that task only. The developer rejected that: they *greatly* prefer that the step's plan be updated and confirmation asked again.

## Consequences

- world-planner (both flavours), planning-workflow.md and the mirrors state: a planning step proceeds only on direct confirmation of the presented plan; any other reply revises the plan and re-asks.
- An ad-hoc planning request starts with a proposed plan (including any planning-branch synchronization it needs) and a confirmation request, not with action.
- Complements `c011-e000-per-step-planning-approval` (per-step approval) and the c011 rule that a planning session never starts without explicit confirmation.
