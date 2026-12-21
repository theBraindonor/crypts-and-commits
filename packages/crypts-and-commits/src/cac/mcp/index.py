from typing import Any

from cac.core import search_index as search_index_core
from cac.core.paths import resolve_project_root
from cac.mcp.instance import mcp


def _hit_to_dict(hit: search_index_core.SearchHit) -> dict[str, Any]:
    return {
        "rank": hit.rank,
        "score": hit.score,
        "object_type": hit.object_type,
        "campaign": hit.campaign,
        "name": hit.name,
        "status": hit.status,
        "updated_on": hit.updated_on,
        "archived": hit.archived,
        "excerpt": hit.excerpt,
    }


@mcp.tool()
def index_status() -> dict[str, Any]:
    """Read freshness and indexed snapshot counts. A missing or stale index carries a recovery
    diagnostic: run cac index rebuild (CLI only, never exposed over MCP), e.g. after switching
    branches. Reads never rebuild or migrate the cache."""
    return search_index_core.status(resolve_project_root())


@mcp.tool()
def index_search(
    phrase: str,
    max_results: int = search_index_core.SEARCH_DEFAULT_MAX_RESULTS,
    skip: int = 0,
    object_type: str | None = None,
    snippet_tokens: int = search_index_core.SEARCH_DEFAULT_SNIPPET_TOKENS,
    include_archived: bool = False,
) -> dict[str, Any]:
    """Search the index for a phrase, ranked by relevance, with a matching excerpt per result.
    object_type filters to one of world, lore, region, boss, campaign, encounter, rumor, quest, ruling,
    wanderer or travel (omit for all). Indexed text: world, lore, region, campaign and encounter
    bodies; boss summary and body; rumor summary, origin and body; quest summary, origin, run details
    (wanderer, run commit, run log) and body; ruling summary, origin, resolution narrative and body;
    wanderer summary and body; travel wanderer, run commit and log. Travels are always archived.
    Every status is searchable; archived records of any type are excluded unless include_archived.
    Missing indexes return built=false and stale indexes return stale=true, both with no hits and a
    recovery diagnostic: run cac index rebuild (CLI only, never automatic or exposed over MCP)."""
    try:
        hits = search_index_core.search(
            resolve_project_root(),
            phrase,
            object_type=object_type,
            limit=max_results,
            offset=skip,
            snippet_tokens=snippet_tokens,
            include_archived=include_archived,
        )
    except search_index_core.StaleIndexError as exc:
        return search_index_core.bounded_response(
            {"built": True, "stale": True, "hits": [], "diagnostic": exc.diagnostic}
        )
    if hits is None:
        return search_index_core.missing_search_result()
    return search_index_core.bounded_response(
        {"built": True, "stale": False, "hits": [_hit_to_dict(hit) for hit in hits]}
    )
