from typing import Any

from cac.core import budget as budget_core
from cac.core import travel as travel_core
from cac.core.paths import resolve_project_root
from cac.mcp.instance import mcp


@mcp.tool()
def travel_start(wanderer: str, run_commit: str, message: str | None = None) -> dict[str, Any]:
    """Start a travel - an append-only run log stored directly in the archive - for an enabled
    wanderer, named <wanderer>-<UTC start timestamp>. run_commit is the commit the run starts from (a
    7-64 character hexadecimal git hash, stored lowercase); message is the first Started entry, which
    defaults to the wanderer and commit."""
    root = resolve_project_root()
    name = travel_core.start_travel(root, wanderer, run_commit, message)
    return travel_core.to_dict(root, name)


@mcp.tool()
def travel_log(name: str, message: str) -> dict[str, Any]:
    """Append a nonblank Progress entry to a travel's log, even if its wanderer was since disabled or
    deleted. Travels have no update, delete, archive or finish tool."""
    root = resolve_project_root()
    travel_core.log_progress(root, name, message)
    return travel_core.to_dict(root, name)


@mcp.tool()
def travel_get(name: str, cursor: str | None = None) -> dict[str, Any]:
    """Show a travel's frontmatter attributes and log. Body is fitted to the response budget; a
    truncated result carries notice and next_cursor - call again with cursor=next_cursor to continue
    (a cursor fails once the record changes)."""
    return budget_core.fit_response(travel_core.get_payload(resolve_project_root(), name), cursor, "travel_get")


@mcp.tool()
def travel_list(cursor: str | None = None, wanderer: str | None = None) -> dict[str, Any]:
    """List travel names sorted by name, optionally only those of one wanderer name (which need not
    still exist), paged under the response budget."""
    page = travel_core.page_travels(resolve_project_root(), cursor, wanderer)
    return {"items": page.items, "next_cursor": page.next_cursor}
