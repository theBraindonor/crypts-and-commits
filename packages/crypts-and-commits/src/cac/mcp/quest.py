from typing import Any

from cac.core import quest as quest_core
from cac.core import references
from cac.core.paths import resolve_project_root
from cac.mcp.instance import mcp


@mcp.tool()
@references.inputs("quest")
def quest_list(cursor: str | None = None, include_archived: bool = False, status: str | None = None) -> dict[str, Any]:
    """Page canonical quest names, optionally including archived records or filtering by status
    (open, promoted, dismissed)."""
    names = quest_core.list_quests(resolve_project_root(), include_archived=include_archived, status=status)
    return references.identity_page(resolve_project_root(), "quest", names, cursor)


@mcp.tool()
@references.inputs("quest")
def quest_get(name: str, cursor: str | None = None) -> dict[str, Any]:
    """Read a quest by canonical name or numbered short reference. Body is fitted to the response budget; a truncated result carries notice and next_cursor - call
    again with cursor=next_cursor to continue (a cursor fails once the record changes)."""
    return quest_core.get_payload(resolve_project_root(), name)


@mcp.tool()
@references.inputs("quest", create=True)
def quest_create(
    name: str,
    body: str,
    summary: str,
    origin: str,
    wanderer: str | None = None,
    run_commit: str | None = None,
    run_log: str | None = None,
) -> dict[str, Any]:
    """Create an open quest with body, routing summary (maximum 500 characters), free-text origin and
    optional run details: wanderer (free text), run_commit (7-64 character hexadecimal git hash,
    stored lowercase) and run_log (free-text reference to the run's log). Run details are never
    validated against other records."""
    quest_core.create_quest(resolve_project_root(), name, body, summary, origin, wanderer, run_commit, run_log)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_update(
    name: str,
    body: str,
    summary: str,
    origin: str,
    wanderer: str | None = None,
    run_commit: str | None = None,
    run_log: str | None = None,
) -> dict[str, Any]:
    """Replace an open quest's body, summary, origin and run details together; a run detail left out is
    cleared. run_commit must be a 7-64 character hexadecimal git hash."""
    quest_core.update_quest(resolve_project_root(), name, body, summary, origin, wanderer, run_commit, run_log)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_promote(name: str, boss: str, message: str | None = None) -> dict[str, Any]:
    """Link an open quest to an existing unassigned proposed/available boss; the boss record is never written."""
    quest_core.promote(resolve_project_root(), name, boss, message)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_dismiss(name: str, message: str) -> dict[str, Any]:
    """Dismiss an open quest with a required reason."""
    quest_core.dismiss(resolve_project_root(), name, message)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_reopen(name: str, message: str) -> dict[str, Any]:
    """Return an unarchived promoted or dismissed quest to open, clearing its boss link and resolution
    and keeping its run details."""
    quest_core.reopen(resolve_project_root(), name, message)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_archive(name: str) -> dict[str, Any]:
    """Archive a promoted or dismissed quest; its name stays reserved and readable."""
    quest_core.archive_quest(resolve_project_root(), name)
    return _read_quest(name)


@mcp.tool()
@references.inputs("quest")
def quest_renumber(name: str, new_name: str) -> dict[str, Any]:
    """Rename a live open or dismissed quest to an unused literal name; promoted quests keep their number."""
    quest_core.renumber(resolve_project_root(), name, new_name)
    return _read_quest(new_name)


def _read_quest(name: str) -> dict[str, Any]:
    return quest_core.get_payload(resolve_project_root(), name)
