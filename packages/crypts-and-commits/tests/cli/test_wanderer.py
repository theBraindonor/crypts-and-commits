from pathlib import Path

import pytest
from cac.cli.app import app
from cac.core import region, wanderer
from typer.testing import CliRunner

runner = CliRunner()


@pytest.fixture(autouse=True)
def regions(tmp_path: Path) -> None:
    for name in ("backend", "frontend"):
        region.create_region(tmp_path, name, "Body.", "Summary.")


def _create(name: str = "w", *extra: str) -> None:
    result = runner.invoke(
        app, ["wanderer", "create", name, "--summary", "Summary.", "--body", "Body.", "--region", "backend", *extra]
    )
    assert result.exit_code == 0, result.output


def test_create_writes_disabled_wanderer(tmp_path: Path) -> None:
    _create("w", "--region", "frontend")

    record = wanderer.read_wanderer(tmp_path, "w")
    assert record.enabled is False
    assert record.regions == ["backend", "frontend"]


def test_create_requires_summary_and_region(tmp_path: Path) -> None:
    no_summary = runner.invoke(app, ["wanderer", "create", "w", "--body", "B.", "--region", "backend"])
    no_region = runner.invoke(app, ["wanderer", "create", "w", "--body", "B.", "--summary", "S."])

    assert no_summary.exit_code == 1
    assert "summary is required" in no_summary.output
    assert no_region.exit_code == 1
    assert "At least one region is required" in no_region.output
    assert wanderer.list_wanderers(tmp_path) == []


def test_create_with_missing_region_fails(tmp_path: Path) -> None:
    result = runner.invoke(app, ["wanderer", "create", "w", "--summary", "S.", "--body", "B.", "--region", "nowhere"])

    assert result.exit_code == 1
    assert "nowhere" in result.output
    assert wanderer.list_wanderers(tmp_path) == []


def test_create_from_body_file(tmp_path: Path) -> None:
    source = tmp_path / "body.md"
    source.write_text("From file.", encoding="utf-8")

    result = runner.invoke(
        app, ["wanderer", "create", "w", "--summary", "S.", "--body-file", str(source), "--region", "backend"]
    )

    assert result.exit_code == 0, result.output
    assert wanderer.read_wanderer(tmp_path, "w").body == "From file."


def test_get_prints_stored_content_without_markup() -> None:
    runner.invoke(
        app,
        [
            "wanderer",
            "create",
            "w",
            "--summary",
            "Uses [tool.uv.workspace].",
            "--body",
            "Body [tool.ruff].",
            "--region",
            "backend",
        ],
    )

    result = runner.invoke(app, ["wanderer", "get", "w"])

    assert result.exit_code == 0, result.output
    assert "[tool.uv.workspace]" in result.output
    assert "[tool.ruff]" in result.output
    assert "enabled: False" in result.output


def test_get_missing_fails() -> None:
    result = runner.invoke(app, ["wanderer", "get", "missing"])

    assert result.exit_code == 1


def test_list_prints_names_or_empty_notice() -> None:
    assert "No wanderers found." in runner.invoke(app, ["wanderer", "list"]).output
    _create("beta")
    _create("alpha")

    result = runner.invoke(app, ["wanderer", "list"])

    assert result.output.split() == ["alpha", "beta"]


def test_update_replaces_body_and_summary(tmp_path: Path) -> None:
    _create()

    result = runner.invoke(app, ["wanderer", "update", "w", "--summary", "New.", "--body", "New body."])

    assert result.exit_code == 0, result.output
    metadata, body = wanderer.read_metadata(tmp_path, "w")
    assert (metadata["summary"], body) == ("New.", "New body.")


def test_enable_disable(tmp_path: Path) -> None:
    _create()

    assert runner.invoke(app, ["wanderer", "enable", "w"]).exit_code == 0
    assert wanderer.read_wanderer(tmp_path, "w").enabled is True
    assert runner.invoke(app, ["wanderer", "disable", "w"]).exit_code == 0
    assert wanderer.read_wanderer(tmp_path, "w").enabled is False
    assert runner.invoke(app, ["wanderer", "enable", "missing"]).exit_code == 1


def test_assign_and_unassign_region(tmp_path: Path) -> None:
    _create()

    assert runner.invoke(app, ["wanderer", "assign-region", "w", "frontend"]).exit_code == 0
    assert runner.invoke(app, ["wanderer", "unassign-region", "w", "backend"]).exit_code == 0
    assert wanderer.read_wanderer(tmp_path, "w").regions == ["frontend"]

    last = runner.invoke(app, ["wanderer", "unassign-region", "w", "frontend"])
    assert last.exit_code == 1
    assert "only region" in last.output
    assert runner.invoke(app, ["wanderer", "assign-region", "w", "nowhere"]).exit_code == 1


def test_delete_prompts_unless_yes(tmp_path: Path) -> None:
    _create()

    declined = runner.invoke(app, ["wanderer", "delete", "w"], input="n\n")
    assert declined.exit_code != 0
    assert wanderer.exists(tmp_path, "w")

    confirmed = runner.invoke(app, ["wanderer", "delete", "w", "--yes"])
    assert confirmed.exit_code == 0, confirmed.output
    assert not wanderer.exists(tmp_path, "w")


def test_region_delete_names_the_wanderer() -> None:
    _create()

    result = runner.invoke(app, ["region", "delete", "backend", "--yes"])

    assert result.exit_code != 0
    assert "wanderer w (regions)" in result.output
