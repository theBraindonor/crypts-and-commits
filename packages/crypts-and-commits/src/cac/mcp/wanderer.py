from typing import Any

from cac.core import budget as budget_core
from cac.core import wanderer as wanderer_core
from cac.core.paths import resolve_project_root
from cac.mcp.instance import mcp


def wanderer_to_dict(wanderer: wanderer_core.Wanderer) -> dict[str, Any]:
    return {"name": wanderer.name, "enabled": wanderer.enabled, "regions": wanderer.regions, "body": wanderer.body}


@mcp.tool()
def wanderer_get(name: str, cursor: str | None = None) -> dict[str, Any]:
    """Show a wanderer's frontmatter attributes, summary, and body - a tightly scoped, mostly autonomous
    workload bounded to the regions it may wander. The attributes include its memory, when it has one:
    notes left by its previous run. Body is fitted to the response budget; a truncated
    result carries notice and next_cursor - call again with cursor=next_cursor to continue (a cursor
    fails once the record changes)."""
    return budget_core.fit_response(wanderer_core.get_payload(resolve_project_root(), name), cursor, "wanderer_get")


@mcp.tool()
def wanderer_list(cursor: str | None = None) -> dict[str, Any]:
    """List wanderer names in the sourcebook, paged under the response budget."""
    page = wanderer_core.page_wanderers(resolve_project_root(), cursor)
    return {"items": page.items, "next_cursor": page.next_cursor}


@mcp.tool()
def wanderer_create(name: str, body: str, summary: str, regions: list[str]) -> dict[str, Any]:
    """Create a disabled wanderer bounded to one or more existing regions, which dictate where it may
    wander. summary is a required short routing summary (max 500 characters). The body follows the
    wanderer template's sections: Purpose, Process, Changes Allowed, Tools and Techniques Allowed and
    Outcome."""
    root = resolve_project_root()
    wanderer_core.create_wanderer(root, name, body, summary, regions)
    return wanderer_to_dict(wanderer_core.read_wanderer(root, name))


@mcp.tool()
def wanderer_update(name: str, body: str, summary: str) -> dict[str, Any]:
    """Replace an existing wanderer's body and summary together; summary (max 500 characters) is
    required so the body never changes without a current summary."""
    root = resolve_project_root()
    wanderer_core.update_wanderer(root, name, body, summary)
    return wanderer_to_dict(wanderer_core.read_wanderer(root, name))


@mcp.tool()
def wanderer_delete(name: str) -> dict[str, str]:
    """Delete a wanderer file, without prompting. No record links to a wanderer; quests name one only
    as free text."""
    path = wanderer_core.delete_wanderer(resolve_project_root(), name)
    return {"deleted": str(path)}


@mcp.tool()
def wanderer_enable(name: str) -> dict[str, Any]:
    """Enable a wanderer so it may be sent out."""
    return wanderer_to_dict(wanderer_core.set_enabled(resolve_project_root(), name, True))


@mcp.tool()
def wanderer_disable(name: str) -> dict[str, Any]:
    """Disable a wanderer so it is not sent out."""
    return wanderer_to_dict(wanderer_core.set_enabled(resolve_project_root(), name, False))


@mcp.tool()
def wanderer_set_memory(name: str, memory: str) -> dict[str, str | None]:
    """Replace a wanderer's whole memory - short notes for its next run (max 1000 characters after
    surrounding whitespace is dropped). Blank text clears it. The wanderer's definition does not
    change, and setting the stored text again changes nothing."""
    return {"name": name, "memory": wanderer_core.set_memory(resolve_project_root(), name, memory)}


@mcp.tool()
def wanderer_assign_region(name: str, region: str) -> dict[str, Any]:
    """Add a region the wanderer may wander (recorded only on the wanderer). Already assigned is a
    no-op."""
    return wanderer_to_dict(wanderer_core.assign_region(resolve_project_root(), name, region))


@mcp.tool()
def wanderer_unassign_region(name: str, region: str) -> dict[str, Any]:
    """Remove a region from the wanderer. Not assigned is a no-op; removing the last region is
    refused."""
    return wanderer_to_dict(wanderer_core.unassign_region(resolve_project_root(), name, region))
