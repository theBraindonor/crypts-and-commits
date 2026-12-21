from typing import Any

from cac.core import budget as budget_core
from cac.core import docs as docs_core
from cac.core.config import DOCS_RESPONSE_BUDGET
from cac.mcp.instance import mcp


@mcp.tool()
def docs_list(cursor: str | None = None) -> dict[str, Any]:
    """List registered reference docs as name + summary pairs, paged under the response budget.
    Docs are framework-owned guide documents (e.g. the phase workflows) - read-only,
    distinct from .sourcebook content. summary is a routing signal; hydrate with docs_get(name)
    for the full body."""
    page = docs_core.page_docs(cursor)
    return {"items": page.items, "next_cursor": page.next_cursor}


@mcp.tool()
def docs_get(name: str, cursor: str | None = None) -> dict[str, Any]:
    """Show a registered doc's full body - planning-workflow for goals/context/triage,
    development-workflow for campaigns/encounters/gates, workflow for the short routing index,
    tool-reference for exact MCP/CLI contracts, branching-guide for worked Git examples,
    migration-guide for upgrades and adoption, or wanderer-guide for setting up and running wanderers.
    Body is fitted to a dedicated, larger docs response budget (docs are a small curated
    set meant to be read whole); a truncated result carries notice and next_cursor - call again
    with cursor=next_cursor to continue."""
    payload = {"name": name, "summary": docs_core.doc_summary(name), "body": docs_core.read_doc(name)}
    # The docs budget has always counted body characters, so full guides keep fitting whole.
    return budget_core.fit_response(
        payload, cursor, "docs_get", budget=DOCS_RESPONSE_BUDGET, measure=lambda page: len(page["body"])
    )
