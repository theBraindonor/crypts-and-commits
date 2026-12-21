---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T04:27:17Z'
encounter: e004-wanderer-integration-guidance
history:
- action: note
  by: John Hoff
  message: The integrated Wanderer Guide and both wanderer skill flavors already require
    an open-PR check before starting a travel and reporting when the check cannot
    be made.
  'on': '2026-12-21T05:28:30Z'
name: c016-e004-one-pull-request-per-run
origin: Developer (John Hoff), c016 e004 drafting; fallback widened after the first
  review
resolution: The integrated Wanderer Guide and both wanderer skill flavors already
  require an open-PR check before starting a travel and reporting when the check cannot
  be made.
status: noted
summary: A wanderer run first checks for an open pull request from its own wanderer-NAME
  branch (gh pr list, pre-approved in the Claude flavor). If one is open, it stops
  and reports before starting a travel, which keeps one pull request per run. If the
  check can't be made (no gh, gh not signed in, no remote, or any other failure),
  the run continues and says so in its report.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:36Z'
---

## Decision

Before starting a travel, a wanderer run checks whether a pull request from its own long-lived `wanderer-NAME` branch is still open (`gh pr list --head wanderer-NAME --state open`). If one is open, the run stops and reports to the developer without starting a travel, so each pull request carries exactly one run. In the Claude Code flavor, `gh pr list` is pre-approved as a read-only command.

If the check cannot be made, the run continues and says in its report that the check was not possible. That covers pull-request tooling that is missing, `gh` that is not signed in, a missing remote, or any other failure of the command. Without pull-request tooling, the run only pushes and leaves the pull request to the developer. If publishing later fails for the same reason, the existing "pushing or opening the pull request fails" stop condition applies.

## Context

The wanderer branch is long-lived, so a second run could otherwise pile onto an unmerged pull request, or fail at `gh pr create` only after all its work was done. The alternatives were adding the run to the open pull request, or documenting the failure only, and the developer chose stop-and-report. The first independent review of e004 noted that `gh` can be installed but still fail. The developer approved widening the fallback from "no tooling" to "any failed check".

## Consequences

The wanderer skill templates (both flavors) and the wanderer-guide gain the check, the fallback and a matching stop condition. The Claude flavor's allowed-tools gains `Bash(gh pr list *)`.
