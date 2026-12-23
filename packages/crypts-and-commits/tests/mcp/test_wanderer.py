from pathlib import Path

import pytest
from cac.core import region, wanderer
from cac.mcp import wanderer as mcp_wanderer


@pytest.fixture(autouse=True)
def regions(tmp_path: Path) -> None:
    for name in ("backend", "frontend"):
        region.create_region(tmp_path, name, "Body.", "Summary.")


def test_wanderer_create_returns_disabled_record() -> None:
    result = mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    assert result == {"name": "w", "enabled": False, "regions": ["backend"], "body": "Body."}


def test_wanderer_create_requires_a_region() -> None:
    with pytest.raises(wanderer.WandererRegionRequiredError):
        mcp_wanderer.wanderer_create("w", "Body.", "Summary.", [])


def test_wanderer_get_returns_metadata_summary_and_body() -> None:
    mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    result = mcp_wanderer.wanderer_get("w")

    assert result["summary"] == "Summary."
    assert result["body"] == "Body."
    assert result["metadata"]["enabled"] is False
    assert "summary" not in result["metadata"]


def test_wanderer_get_missing_raises() -> None:
    with pytest.raises(wanderer.WandererNotFoundError):
        mcp_wanderer.wanderer_get("missing")


def test_wanderer_list_returns_items_and_cursor() -> None:
    mcp_wanderer.wanderer_create("b", "Body.", "Summary.", ["backend"])
    mcp_wanderer.wanderer_create("a", "Body.", "Summary.", ["backend"])

    assert mcp_wanderer.wanderer_list() == {"items": ["a", "b"], "next_cursor": None}


def test_wanderer_update_enable_disable_and_regions() -> None:
    mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    assert mcp_wanderer.wanderer_update("w", "New.", "New summary.")["body"] == "New."
    assert mcp_wanderer.wanderer_enable("w")["enabled"] is True
    assert mcp_wanderer.wanderer_disable("w")["enabled"] is False
    assert mcp_wanderer.wanderer_assign_region("w", "frontend")["regions"] == ["backend", "frontend"]
    assert mcp_wanderer.wanderer_unassign_region("w", "backend")["regions"] == ["frontend"]
    with pytest.raises(wanderer.WandererRegionRequiredError):
        mcp_wanderer.wanderer_unassign_region("w", "frontend")


def test_wanderer_delete_removes_without_prompting(tmp_path: Path) -> None:
    mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    result = mcp_wanderer.wanderer_delete("w")

    assert result["deleted"].endswith("w.md")
    assert not wanderer.exists(tmp_path, "w")


def test_wanderer_set_memory_sets_shows_and_clears() -> None:
    mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    assert mcp_wanderer.wanderer_set_memory("w", "Notes.\n") == {"name": "w", "memory": "Notes."}
    assert mcp_wanderer.wanderer_get("w")["metadata"]["memory"] == "Notes."
    assert mcp_wanderer.wanderer_set_memory("w", "") == {"name": "w", "memory": None}
    assert "memory" not in mcp_wanderer.wanderer_get("w")["metadata"]


def test_wanderer_set_memory_refuses_long_text_and_missing_wanderers() -> None:
    mcp_wanderer.wanderer_create("w", "Body.", "Summary.", ["backend"])

    with pytest.raises(wanderer.MemoryTooLongError):
        mcp_wanderer.wanderer_set_memory("w", "x" * 1001)
    with pytest.raises(wanderer.WandererNotFoundError):
        mcp_wanderer.wanderer_set_memory("missing", "Notes.")
