from pathlib import Path

import pytest
from cac.cli.app import app
from cac.core import region, travel, wanderer
from typer.testing import CliRunner

runner = CliRunner()


@pytest.fixture(autouse=True)
def scout(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")
    wanderer.create_wanderer(tmp_path, "scout", "Body.", "Summary.", ["backend"])
    wanderer.set_enabled(tmp_path, "scout", True)


def _start(*extra: str) -> str:
    result = runner.invoke(app, ["travel", "start", "scout", "--run-commit", "abcdef1", *extra])
    assert result.exit_code == 0, result.output
    return travel.list_travels(Path.cwd())[-1]


def test_start_log_and_get(tmp_path: Path) -> None:
    name = _start("-m", "Setting out [tool.uv].")
    logged = runner.invoke(app, ["travel", "log", name, "-m", "Found [tool.ruff]."])
    assert logged.exit_code == 0, logged.output

    result = runner.invoke(app, ["travel", "get", name])

    assert result.exit_code == 0, result.output
    assert "[tool.uv]" in result.output
    assert "[tool.ruff]" in result.output
    assert "archived: True" in result.output


def test_start_failures_exit_1(tmp_path: Path) -> None:
    bad_commit = runner.invoke(app, ["travel", "start", "scout", "--run-commit", "nothex"])
    missing = runner.invoke(app, ["travel", "start", "nobody", "--run-commit", "abcdef1"])
    wanderer.set_enabled(tmp_path, "scout", False)
    disabled = runner.invoke(app, ["travel", "start", "scout", "--run-commit", "abcdef1"])

    assert (bad_commit.exit_code, missing.exit_code, disabled.exit_code) == (1, 1, 1)
    assert "disabled" in disabled.output
    assert travel.list_travels(tmp_path) == []


def test_log_requires_nonblank_message_and_existing_travel() -> None:
    name = _start()

    assert runner.invoke(app, ["travel", "log", name, "-m", "  "]).exit_code == 1
    assert runner.invoke(app, ["travel", "log", "missing-20260101T000000Z", "-m", "x"]).exit_code == 1


def test_list_with_and_without_wanderer_filter() -> None:
    assert "No travels found." in runner.invoke(app, ["travel", "list"]).output
    name = _start()

    assert runner.invoke(app, ["travel", "list"]).output.split() == [name]
    assert runner.invoke(app, ["travel", "list", "-w", "scout"]).output.split() == [name]
    assert "No travels found." in runner.invoke(app, ["travel", "list", "-w", "other"]).output
