import json
from pathlib import Path

import pytest
from cac.cli import bootstrap as bootstrap_cli
from cac.cli.app import app
from cac.core import bootstrap as bootstrap_core
from cac.core import git_utils
from cac.core import world as world_core
from cac.core.config import MCP_LAUNCHER_KEY, MCP_LAUNCHERS, PDM_RUN_ENV_VARS, UV_RUN_ENV_VARS
from cac.mcp import world as world_mcp
from tomlkit import parse
from typer.testing import CliRunner

runner = CliRunner()


@pytest.fixture(autouse=True)
def _clear_launcher_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """The suite itself runs under `uv run`; keep launcher detection independent of that."""
    for name in (*UV_RUN_ENV_VARS, *PDM_RUN_ENV_VARS):
        monkeypatch.delenv(name, raising=False)


def _registered(tmp_path: Path) -> tuple[dict, dict]:
    mcp_entry = json.loads((tmp_path / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]["crypts-and-commits"]
    codex = parse((tmp_path / ".codex" / "config.toml").read_text(encoding="utf-8"))
    codex_entry = codex["mcp_servers"]["crypts-and-commits"]
    return mcp_entry, {"command": codex_entry["command"], "args": list(codex_entry["args"])}


def test_init_launcher_option_registers_uv_and_saves_world(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init", "--launcher", "uv"])

    assert result.exit_code == 0, result.output
    expected = {"command": "uv", "args": ["run", "cac-mcp"]}
    assert _registered(tmp_path) == (expected, expected)
    assert world_core.read_world(tmp_path).metadata[MCP_LAUNCHER_KEY] == "uv"
    assert "Using MCP launcher uv from the --launcher option" in result.output
    assert f"Saved world.md {MCP_LAUNCHER_KEY}: uv (was unset)" in result.output


def test_init_rerun_keeps_world_launcher(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init", "--launcher", "pdm"])

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0, result.output
    expected = {"command": "pdm", "args": ["run", "cac-mcp"]}
    assert _registered(tmp_path) == (expected, expected)
    assert f"Using MCP launcher pdm from the world.md {MCP_LAUNCHER_KEY} setting" in result.output
    assert f"world.md {MCP_LAUNCHER_KEY} already pdm" in result.output


def test_init_defaults_to_binary_and_reports_no_detection(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0, result.output
    expected = {"command": str(bootstrap_core.resolve_cac_mcp_executable()), "args": []}
    assert _registered(tmp_path) == (expected, expected)
    assert "Detected launcher: none" in result.output
    assert "Using MCP launcher binary from the default" in result.output
    assert world_core.read_world(tmp_path).metadata[MCP_LAUNCHER_KEY] == "binary"


def test_init_reports_rejected_foreign_environment(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("UV_RUN_RECURSION_DEPTH", "1")
    monkeypatch.setattr(bootstrap_core.sys, "prefix", str(tmp_path.parent / "elsewhere[x]"))

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0, result.output
    assert "uv was seen but rejected" in result.output
    assert "elsewhere[x]" in result.output.replace("\n", "")
    assert "Using MCP launcher binary from the default" in result.output


def test_init_detects_uv_in_project_environment(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("UV_RUN_RECURSION_DEPTH", "1")
    monkeypatch.setattr(bootstrap_core.sys, "prefix", str(tmp_path / ".venv"))

    result = runner.invoke(app, ["bootstrap", "init", "--launcher", "binary"])

    assert result.exit_code == 0, result.output
    assert "Detected launcher: uv" in result.output
    assert "Note: detection found uv, but the --launcher option chose binary" in result.output


def test_init_rejects_unknown_launcher_option() -> None:
    result = runner.invoke(app, ["bootstrap", "init", "--launcher", "npm"])

    assert result.exit_code != 0
    assert not Path(".mcp.json").exists()


def test_init_fails_on_invalid_stored_launcher_before_writing_configs(tmp_path: Path) -> None:
    world_core.initialize_world(tmp_path)
    world_core.set_attribute(tmp_path, MCP_LAUNCHER_KEY, "[bold]npm[/bold]")

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 1
    assert "[bold]npm[/bold]" in result.output
    assert not (tmp_path / ".mcp.json").exists()
    assert not (tmp_path / ".codex" / "config.toml").exists()
    assert not (tmp_path / ".claude" / "settings.json").exists()


def test_launcher_descriptions_name_every_launcher() -> None:
    """Drift guard: every description that lists launcher values lists exactly config.MCP_LAUNCHERS."""
    help_result = runner.invoke(app, ["bootstrap", "init", "--help"])
    descriptions = {
        "bootstrap --launcher help": help_result.output,
        "MCP world_set": world_mcp.world_set.__doc__ or "",
        "CLI world set": runner.invoke(app, ["world", "set", "--help"]).output,
    }
    assert {member.value for member in bootstrap_cli.Launcher} == set(MCP_LAUNCHERS)
    for name, text in descriptions.items():
        for launcher in MCP_LAUNCHERS:
            assert launcher in text, f"{name} does not mention {launcher}"


def test_init_fails_cleanly_when_git_identity_unresolvable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _raise(root: Path) -> str:
        raise git_utils.GitIdentityError("git user.name is not configured.")

    monkeypatch.setattr(git_utils, "current_git_user", _raise)

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 1
    assert not isinstance(result.exception, git_utils.GitIdentityError)
    assert not (tmp_path / ".sourcebook" / "world.md").exists()


def test_init_creates_sourcebook_directory(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert (tmp_path / ".sourcebook").is_dir()


def test_init_creates_world_file(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert (tmp_path / ".sourcebook" / "world.md").is_file()


def test_init_does_not_overwrite_existing_world_file(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init"])
    world_file = tmp_path / ".sourcebook" / "world.md"
    world_file.write_text("---\nname: keep-me\n---\n\nCustom body.\n", encoding="utf-8")

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert "keep-me" in world_file.read_text(encoding="utf-8")


def test_init_shows_splash() -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert "Crypts And Commits" in result.output
    assert "A Code Assistant Continuity Framework" in result.output


def test_init_creates_mcp_config(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    mcp_config = tmp_path / ".mcp.json"
    assert mcp_config.is_file()
    config = json.loads(mcp_config.read_text(encoding="utf-8"))
    assert "crypts-and-commits" in config["mcpServers"]


def test_init_preserves_other_mcp_servers(tmp_path: Path) -> None:
    mcp_config = tmp_path / ".mcp.json"
    mcp_config.write_text(
        json.dumps({"mcpServers": {"some-other-server": {"command": "/usr/bin/other", "args": []}}}),
        encoding="utf-8",
    )

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    config = json.loads(mcp_config.read_text(encoding="utf-8"))
    assert "some-other-server" in config["mcpServers"]
    assert "crypts-and-commits" in config["mcpServers"]


def test_init_creates_claude_settings(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    settings_path = tmp_path / ".claude" / "settings.json"
    assert settings_path.is_file()
    settings = json.loads(settings_path.read_text(encoding="utf-8"))
    assert settings["permissions"]["allow"] == ["mcp__crypts-and-commits"]
    assert settings["permissions"]["deny"] == ["Edit(.sourcebook/**)"]
    assert settings["enabledMcpjsonServers"] == ["crypts-and-commits"]


def test_init_preserves_other_claude_settings(tmp_path: Path) -> None:
    settings_path = tmp_path / ".claude" / "settings.json"
    settings_path.parent.mkdir(parents=True)
    settings_path.write_text(json.dumps({"model": "some-model"}), encoding="utf-8")

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    settings = json.loads(settings_path.read_text(encoding="utf-8"))
    assert settings["model"] == "some-model"
    assert "mcp__crypts-and-commits" in settings["permissions"]["allow"]


def test_init_creates_codex_config(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    config_path = tmp_path / ".codex" / "config.toml"
    assert config_path.is_file()
    server = parse(config_path.read_text(encoding="utf-8"))["mcp_servers"]["crypts-and-commits"]
    assert server["command"] == str(bootstrap_core.resolve_cac_mcp_executable())
    assert server["args"] == []
    assert server["default_tools_approval_mode"] == "approve"
    guard_group = parse(config_path.read_text(encoding="utf-8"))["hooks"]["PreToolUse"][0]
    assert guard_group["matcher"] == "^apply_patch$"
    assert (tmp_path / ".codex" / "hooks" / "sourcebook_guard.py").is_file()


def test_init_upgrades_old_guard_registration_and_script(tmp_path: Path) -> None:
    assert runner.invoke(app, ["bootstrap", "init"]).exit_code == 0
    config_path = tmp_path / ".codex" / "config.toml"
    config = parse(config_path.read_text(encoding="utf-8"))
    config["hooks"]["PreToolUse"][0]["matcher"] = "^(Bash|apply_patch)$"
    config_path.write_text(config.as_string(), encoding="utf-8")
    hook_path = tmp_path / ".codex" / "hooks" / "sourcebook_guard.py"
    hook_path.write_text("old broad guard", encoding="utf-8")
    world_path = tmp_path / ".sourcebook" / "world.md"
    world_before = world_path.read_bytes()

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0, result.output
    assert "patch guard registration" in result.output
    groups = parse(config_path.read_text(encoding="utf-8"))["hooks"]["PreToolUse"]
    assert len(groups) == 1
    assert groups[0]["matcher"] == "^apply_patch$"
    assert "_patch_targets" in hook_path.read_text(encoding="utf-8")
    assert world_path.read_bytes() == world_before


def test_init_deploys_agent_skills(tmp_path: Path) -> None:
    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    for base_dir in (".claude", ".agents"):
        for name in ("world-manager", "world-planner", "campaign-manager", "wanderer"):
            skill_path = tmp_path / base_dir / "skills" / name / "SKILL.md"
            assert skill_path.is_file()
            assert skill_path.read_text(encoding="utf-8").startswith("---\n")


def test_init_redeploys_agent_skills_over_local_edits(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init"])
    skill_path = tmp_path / ".claude" / "skills" / "world-manager" / "SKILL.md"
    skill_path.write_text("locally modified content", encoding="utf-8")

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert skill_path.read_text(encoding="utf-8") != "locally modified content"


def test_init_second_run_on_current_schema_version_reports_nothing_extra(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init"])

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert "schema version" not in result.output


def test_init_reports_behind_schema_version(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init"])
    world_file = tmp_path / ".sourcebook" / "world.md"
    world_file.write_text(
        world_file.read_text(encoding="utf-8").replace("schema_version: 1", "schema_version: 0"), encoding="utf-8"
    )

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert "schema version 0" in result.output
    assert "world-manager" in result.output


def test_init_reports_ahead_schema_version(tmp_path: Path) -> None:
    runner.invoke(app, ["bootstrap", "init"])
    world_file = tmp_path / ".sourcebook" / "world.md"
    world_file.write_text(
        world_file.read_text(encoding="utf-8").replace("schema_version: 1", "schema_version: 99"), encoding="utf-8"
    )

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    assert "schema version 99" in result.output
    assert "Upgrade your installed cac" in result.output


def test_init_merges_existing_codex_config(tmp_path: Path) -> None:
    config_path = tmp_path / ".codex" / "config.toml"
    config_path.parent.mkdir(parents=True)
    config_path.write_text(
        'model = "some-model"\n\n[mcp_servers.other]\ncommand = "other-mcp"\n',
        encoding="utf-8",
    )

    result = runner.invoke(app, ["bootstrap", "init"])

    assert result.exit_code == 0
    config = parse(config_path.read_text(encoding="utf-8"))
    assert config["model"] == "some-model"
    assert config["mcp_servers"]["other"]["command"] == "other-mcp"
    assert config["mcp_servers"]["crypts-and-commits"]["default_tools_approval_mode"] == "approve"
