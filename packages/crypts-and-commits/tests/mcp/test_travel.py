from pathlib import Path

import pytest
from cac.core import region, travel, wanderer
from cac.mcp import travel as mcp_travel


@pytest.fixture(autouse=True)
def scout(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")
    wanderer.create_wanderer(tmp_path, "scout", "Body.", "Summary.", ["backend"])
    wanderer.set_enabled(tmp_path, "scout", True)


def test_travel_start_and_log_return_the_record() -> None:
    started = mcp_travel.travel_start("scout", "ABCDEF1", "Setting out.")

    assert started["name"].startswith("scout-")
    assert started["wanderer"] == "scout"
    assert started["run_commit"] == "abcdef1"
    assert "Setting out." in started["body"]

    logged = mcp_travel.travel_log(started["name"], "Halfway.")
    assert "Halfway." in logged["body"]


def test_travel_start_refuses_disabled_wanderer(tmp_path: Path) -> None:
    wanderer.set_enabled(tmp_path, "scout", False)

    with pytest.raises(travel.WandererNotEnabledError):
        mcp_travel.travel_start("scout", "abcdef1")


def test_travel_get_and_list() -> None:
    name = mcp_travel.travel_start("scout", "abcdef1")["name"]

    result = mcp_travel.travel_get(name)
    assert result["metadata"]["archived"] is True
    assert "## Log" in result["body"]
    assert mcp_travel.travel_list() == {"items": [name], "next_cursor": None}
    assert mcp_travel.travel_list(wanderer="other") == {"items": [], "next_cursor": None}


def test_travel_get_missing_raises() -> None:
    with pytest.raises(travel.TravelNotFoundError):
        mcp_travel.travel_get("missing-20260101T000000Z")
