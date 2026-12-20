import json
import os
import sys
import sysconfig
from collections.abc import Mapping
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tomlkit import aot, document, parse, table

from cac.core import templates
from cac.core import world as world_core
from cac.core.config import (
    CAC_MCP_SCRIPT_NAME,
    MCP_LAUNCHER_BINARY,
    MCP_LAUNCHER_KEY,
    MCP_LAUNCHER_PDM,
    MCP_LAUNCHER_UV,
    MCP_LAUNCHERS,
    MCP_SERVER_NAME,
    PDM_RUN_ENV_VARS,
    SOURCEBOOK_DIR_NAME,
    UV_RUN_ENV_VARS,
)
from cac.core.paths import claude_settings_path, codex_config_path, mcp_config_path, sourcebook_dir

LAUNCHER_SOURCE_OPTION = "option"
LAUNCHER_SOURCE_WORLD = "world"
LAUNCHER_SOURCE_DETECTED = "detected"
LAUNCHER_SOURCE_DEFAULT = "default"

_CODEX_GUARD_HOOK_RELATIVE_PATH = Path(".codex/hooks/sourcebook_guard.py")
_CODEX_GUARD_HOOK_COMMAND = "python3 .codex/hooks/sourcebook_guard.py"
_CODEX_GUARD_HOOK_WINDOWS_COMMAND = r"py -3 .codex\hooks\sourcebook_guard.py"


def initialize(root: Path) -> tuple[Path, bool]:
    """Create the .sourcebook directory under root.

    Returns the sourcebook directory path and whether it was newly created.
    """
    directory = sourcebook_dir(root)
    created = not directory.exists()
    directory.mkdir(exist_ok=True)
    return directory, created


def resolve_cac_mcp_executable() -> Path:
    """Resolve the cac-mcp console script installed alongside the running interpreter.

    Console scripts are installed into the interpreter's own scripts directory
    (a venv's Scripts/bin folder), which is not necessarily on PATH - so the path is
    derived from the running interpreter rather than assumed to be resolvable by name.
    """
    scripts_dir = Path(sysconfig.get_path("scripts"))
    filename = f"{CAC_MCP_SCRIPT_NAME}.exe" if os.name == "nt" else CAC_MCP_SCRIPT_NAME
    return scripts_dir / filename


class InvalidLauncherError(ValueError):
    """The world's stored mcp_launcher value is not a supported launcher."""


@dataclass(frozen=True)
class LauncherDetection:
    """What the bootstrap process environment says about how it was launched.

    ``seen`` is the package manager whose run environment variables are present;
    ``launcher`` is that same value only when the running interpreter's
    environment lies inside the project root, otherwise None (a foreign
    environment such as ``uvx`` or another project's venv).
    """

    launcher: str | None
    seen: str | None
    prefix: Path


@dataclass(frozen=True)
class LauncherChoice:
    launcher: str
    source: str
    detection: LauncherDetection
    world_updated: bool
    stored: str | None


def detect_launcher(
    root: Path, environ: Mapping[str, str] | None = None, prefix: str | Path | None = None
) -> LauncherDetection:
    """Detect whether bootstrap runs under ``uv run`` or ``pdm run`` in the project's own environment."""
    environ = os.environ if environ is None else environ
    prefix_path = Path(sys.prefix if prefix is None else prefix).resolve()
    if any(name in environ for name in UV_RUN_ENV_VARS):
        seen = MCP_LAUNCHER_UV
    elif any(name in environ for name in PDM_RUN_ENV_VARS):
        seen = MCP_LAUNCHER_PDM
    else:
        return LauncherDetection(launcher=None, seen=None, prefix=prefix_path)
    inside = prefix_path.is_relative_to(root.resolve())
    return LauncherDetection(launcher=seen if inside else None, seen=seen, prefix=prefix_path)


def resolve_launcher(
    root: Path,
    option: str | None = None,
    *,
    environ: Mapping[str, str] | None = None,
    prefix: str | Path | None = None,
) -> LauncherChoice:
    """Choose the MCP launcher: option, then the world setting, then detection, then the binary.

    Persists the choice to the world's mcp_launcher setting when it is missing or the
    option changes it. Raises InvalidLauncherError for an unsupported stored value
    (checked before anything is written) or option.
    """
    if option is not None and option not in MCP_LAUNCHERS:
        raise InvalidLauncherError(f"Unsupported MCP launcher {option!r}; expected one of: {', '.join(MCP_LAUNCHERS)}.")
    stored = world_core.read_world(root).metadata.get(MCP_LAUNCHER_KEY)
    if stored is not None and stored not in MCP_LAUNCHERS:
        raise InvalidLauncherError(
            f"world.md {MCP_LAUNCHER_KEY} is {stored!r}, which is not a supported MCP launcher; "
            f"expected one of: {', '.join(MCP_LAUNCHERS)}."
        )
    detection = detect_launcher(root, environ, prefix)
    if option is not None:
        launcher, source = option, LAUNCHER_SOURCE_OPTION
    elif stored is not None:
        launcher, source = stored, LAUNCHER_SOURCE_WORLD
    elif detection.launcher is not None:
        launcher, source = detection.launcher, LAUNCHER_SOURCE_DETECTED
    else:
        launcher, source = MCP_LAUNCHER_BINARY, LAUNCHER_SOURCE_DEFAULT
    world_updated = stored != launcher
    if world_updated:
        world_core.set_attribute(root, MCP_LAUNCHER_KEY, launcher)
    return LauncherChoice(
        launcher=launcher, source=source, detection=detection, world_updated=world_updated, stored=stored
    )


def mcp_server_command(launcher: str) -> tuple[str, list[str]]:
    """Return the command and args that register the MCP server for a launcher."""
    if launcher == MCP_LAUNCHER_UV:
        return "uv", ["run", CAC_MCP_SCRIPT_NAME]
    if launcher == MCP_LAUNCHER_PDM:
        return "pdm", ["run", CAC_MCP_SCRIPT_NAME]
    if launcher == MCP_LAUNCHER_BINARY:
        return str(resolve_cac_mcp_executable()), []
    raise InvalidLauncherError(f"Unsupported MCP launcher {launcher!r}; expected one of: {', '.join(MCP_LAUNCHERS)}.")


def initialize_mcp_config(root: Path, launcher: str = MCP_LAUNCHER_BINARY) -> tuple[Path, bool]:
    """Write, or merge into, .mcp.json at the project root, registering the
    crypts-and-commits MCP server with the launcher's command (the installed
    binary's absolute path by default). Existing entries for other servers are preserved.

    Returns the config path and whether the crypts-and-commits entry was newly added or changed.
    """
    path = mcp_config_path(root)
    config: dict[str, Any] = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    servers = config.setdefault("mcpServers", {})
    command, args = mcp_server_command(launcher)
    entry = {"command": command, "args": args}
    changed = servers.get(MCP_SERVER_NAME) != entry
    servers[MCP_SERVER_NAME] = entry

    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    return path, changed


def initialize_claude_settings(root: Path) -> tuple[Path, bool]:
    """Write, or merge into, .claude/settings.json at the project root: allow the
    crypts-and-commits MCP server's tools, deny direct Edit access to
    .sourcebook, and trust the .mcp.json crypts-and-commits entry. Existing keys and
    list entries are preserved.

    Returns the settings path and whether anything was newly added.
    """
    path = claude_settings_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    settings: dict[str, Any] = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    permissions = settings.setdefault("permissions", {})
    allow = permissions.setdefault("allow", [])
    deny = permissions.setdefault("deny", [])
    enabled_servers = settings.setdefault("enabledMcpjsonServers", [])

    changed = False
    for entry, entries in (
        (f"mcp__{MCP_SERVER_NAME}", allow),
        (f"Edit({SOURCEBOOK_DIR_NAME}/**)", deny),
    ):
        if entry not in entries:
            entries.append(entry)
            changed = True
    if MCP_SERVER_NAME not in enabled_servers:
        enabled_servers.append(MCP_SERVER_NAME)
        changed = True

    path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")
    return path, changed


def initialize_codex_config(root: Path, launcher: str = MCP_LAUNCHER_BINARY) -> tuple[Path, bool]:
    """Write, or merge into, .codex/config.toml at the project root.

    Registers the crypts-and-commits MCP server with the launcher's command
    (the installed binary's absolute path by default) while preserving unrelated
    Codex configuration and TOML document formatting where possible. Returns
    the config path and whether the document was changed.
    """
    path = codex_config_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    config = parse(path.read_text(encoding="utf-8")) if path.exists() else document()

    changed = False
    servers = config.get("mcp_servers")
    if servers is None:
        servers = table()
        config["mcp_servers"] = servers
        changed = True

    server = servers.get(MCP_SERVER_NAME)
    if server is None:
        server = table()
        servers[MCP_SERVER_NAME] = server
        changed = True

    command, args = mcp_server_command(launcher)
    required_settings = {
        "command": command,
        "args": args,
        "default_tools_approval_mode": "approve",
    }
    for key, value in required_settings.items():
        if server.get(key) != value:
            server[key] = value
            changed = True

    hooks = config.get("hooks")
    if hooks is None:
        hooks = table()
        config["hooks"] = hooks
        changed = True

    pre_tool_use = hooks.get("PreToolUse")
    if pre_tool_use is None:
        pre_tool_use = aot()
        hooks["PreToolUse"] = pre_tool_use
        changed = True

    hook_registered = False
    replacement = None
    for group_index in range(len(pre_tool_use) - 1, -1, -1):
        group = pre_tool_use[group_index]
        matcher = group.get("matcher")
        if matcher not in {"^(Bash|apply_patch)$", "^apply_patch$"}:
            continue
        group_hooks = group.get("hooks", [])
        matching = []
        for hook_index, hook in enumerate(group_hooks):
            if (
                hook.get("type") == "command"
                and hook.get("command") == _CODEX_GUARD_HOOK_COMMAND
                and hook.get("command_windows") == _CODEX_GUARD_HOOK_WINDOWS_COMMAND
            ):
                matching.append(hook_index)
        if not matching:
            continue
        if matcher == "^apply_patch$" and not hook_registered:
            hook_registered = True
            matching.pop(0)  # Keep one existing registration, including its custom settings.
        elif replacement is None:
            replacement = deepcopy(group)
            replacement["matcher"] = "^apply_patch$"
            replacement["hooks"] = aot()
            replacement["hooks"].append(deepcopy(group_hooks[matching[0]]))
        for hook_index in reversed(matching):
            group_hooks.pop(hook_index)
            changed = True
        if not group_hooks:
            pre_tool_use.pop(group_index)

    if not hook_registered:
        if replacement is None:
            replacement = table()
            replacement["matcher"] = "^apply_patch$"
            replacement["hooks"] = aot()
            hook = table()
            hook["type"] = "command"
            hook["command"] = _CODEX_GUARD_HOOK_COMMAND
            hook["command_windows"] = _CODEX_GUARD_HOOK_WINDOWS_COMMAND
            hook["timeout"] = 5
            hook["statusMessage"] = "Checking .sourcebook patch targets"
            replacement["hooks"].append(hook)
        pre_tool_use.append(replacement)
        changed = True

    if changed:
        path.write_text(config.as_string(), encoding="utf-8")
    return path, changed


def initialize_codex_guard_hook(root: Path) -> tuple[Path, bool]:
    """Deploy the framework-owned Codex sourcebook guard hook.

    The hook is intentionally overwritten on subsequent bootstrap runs so a
    newer cac release can tighten or correct the framework guardrail.
    """
    path = root / _CODEX_GUARD_HOOK_RELATIVE_PATH
    content = templates.load("codex", "sourcebook_guard.py")
    path.parent.mkdir(parents=True, exist_ok=True)
    changed = not path.exists() or path.read_text(encoding="utf-8") != content
    if changed:
        path.write_text(content, encoding="utf-8")
    return path, changed
