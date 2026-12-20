from enum import Enum
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console, Group
from rich.markup import escape
from rich.panel import Panel
from rich.text import Text

from cac.cli.common import fail
from cac.core import bootstrap as bootstrap_core
from cac.core import skills as skills_core
from cac.core import world as world_core
from cac.core.config import MCP_LAUNCHER_KEY, MCP_LAUNCHERS
from cac.core.git_utils import GitIdentityError

TITLE = "Crypts And Commits"
SUBTITLE = "A Code Assistant Continuity Framework"

# Built from the core constant so the CLI choices cannot drift from core.
Launcher = Enum("Launcher", {value.upper(): value for value in MCP_LAUNCHERS}, type=str)

_SOURCE_DESCRIPTIONS = {
    bootstrap_core.LAUNCHER_SOURCE_OPTION: "the --launcher option",
    bootstrap_core.LAUNCHER_SOURCE_WORLD: f"the world.md {MCP_LAUNCHER_KEY} setting",
    bootstrap_core.LAUNCHER_SOURCE_DETECTED: "detection",
    bootstrap_core.LAUNCHER_SOURCE_DEFAULT: "the default",
}

app = typer.Typer(help="Bootstrap a repository for Crypts and Commits.")
console = Console()


@app.command()
def init(
    launcher: Annotated[
        Launcher | None,
        typer.Option(
            "--launcher",
            help=(
                "How MCP clients launch the server: uv (`uv run cac-mcp`), pdm (`pdm run cac-mcp`) or binary "
                f"(the installed cac-mcp path). Saved as world.md {MCP_LAUNCHER_KEY}. Default: the saved "
                "setting, else detected from `uv run`/`pdm run` in the project's own environment, else binary."
            ),
            case_sensitive=False,
        ),
    ] = None,
) -> None:
    """Create the .sourcebook directory and world file in the current repository."""
    _show_splash()
    root = Path.cwd()

    sourcebook_dir, sourcebook_created = bootstrap_core.initialize(root)
    _report(sourcebook_dir, sourcebook_created)

    try:
        world_path, world_created = world_core.initialize_world(root)
    except GitIdentityError as exc:
        fail(console, str(exc))
    _report(world_path, world_created)
    if not world_created:
        _report_schema_version(world_core.check_schema_version(root))

    try:
        choice = bootstrap_core.resolve_launcher(root, launcher.value if launcher is not None else None)
    except bootstrap_core.InvalidLauncherError as exc:
        fail(console, escape(str(exc)))
    _report_launcher(choice)

    mcp_config_path, mcp_config_changed = bootstrap_core.initialize_mcp_config(root, choice.launcher)
    _report_mcp_config(mcp_config_path, mcp_config_changed)

    claude_settings_path, claude_settings_changed = bootstrap_core.initialize_claude_settings(root)
    _report_claude_settings(claude_settings_path, claude_settings_changed)

    codex_config_path, codex_config_changed = bootstrap_core.initialize_codex_config(root, choice.launcher)
    _report_codex_config(codex_config_path, codex_config_changed)

    codex_hook_path, codex_hook_changed = bootstrap_core.initialize_codex_guard_hook(root)
    _report_codex_guard_hook(codex_hook_path, codex_hook_changed)

    for skill_path, skill_changed in skills_core.deploy_skills(root):
        _report_skill(skill_path, skill_changed)


def _report(path: Path, created: bool) -> None:
    if created:
        console.print(f"Created [bold green]{path}[/bold green]")
    else:
        console.print(f"[bold yellow]{path}[/bold yellow] already exists")


def _report_schema_version(status: world_core.SchemaVersionStatus) -> None:
    if status.outcome == world_core.SCHEMA_VERSION_OUTCOME_BEHIND:
        console.print(
            f"[bold red]This sourcebook is on schema version {status.stored}[/bold red], behind the "
            f"current version {status.current}. Ask your coding assistant to use the [bold]world-manager[/bold] "
            'skill to migrate it - it consults the migration-guide doc (docs_get("migration-guide") / '
            "cac docs get migration-guide) for the exact steps."
        )
    elif status.outcome == world_core.SCHEMA_VERSION_OUTCOME_AHEAD:
        console.print(
            f"[bold red]This sourcebook is on schema version {status.stored}[/bold red], ahead of the "
            f"installed cac's version {status.current}. Upgrade your installed cac package."
        )


def _report_launcher(choice: bootstrap_core.LauncherChoice) -> None:
    detection = choice.detection
    prefix = escape(str(detection.prefix))
    if detection.seen is None:
        console.print("Detected launcher: none (not run via `uv run` or `pdm run`)")
    elif detection.launcher is None:
        console.print(
            f"Detected launcher: {detection.seen} was seen but rejected - the running environment "
            f"[bold yellow]{prefix}[/bold yellow] is outside this project"
        )
    else:
        console.print(f"Detected launcher: {detection.seen} (environment [bold green]{prefix}[/bold green])")

    console.print(
        f"Using MCP launcher [bold green]{choice.launcher}[/bold green] from {_SOURCE_DESCRIPTIONS[choice.source]}"
    )
    if detection.launcher is not None and detection.launcher != choice.launcher:
        console.print(
            f"[bold yellow]Note:[/bold yellow] detection found {detection.launcher}, but "
            f"{_SOURCE_DESCRIPTIONS[choice.source]} chose {choice.launcher}"
        )
    if choice.world_updated:
        previous = "unset" if choice.stored is None else escape(str(choice.stored))
        console.print(f"Saved world.md {MCP_LAUNCHER_KEY}: {choice.launcher} (was {previous})")
    else:
        console.print(f"world.md {MCP_LAUNCHER_KEY} already {choice.launcher}")


def _report_mcp_config(path: Path, changed: bool) -> None:
    if changed:
        console.print(f"Registered the crypts-and-commits MCP server in [bold green]{path}[/bold green]")
    else:
        console.print(f"[bold yellow]{path}[/bold yellow] already registers the crypts-and-commits MCP server")


def _report_claude_settings(path: Path, changed: bool) -> None:
    if changed:
        console.print(f"Updated permissions in [bold green]{path}[/bold green]")
    else:
        console.print(f"[bold yellow]{path}[/bold yellow] already has the required permissions")


def _report_codex_config(path: Path, changed: bool) -> None:
    if changed:
        console.print(
            f"Updated the crypts-and-commits MCP server and patch guard registration in [bold green]{path}[/bold green]"
        )
    else:
        console.print(
            f"[bold yellow]{path}[/bold yellow] already has the current MCP server and patch guard registration"
        )


def _report_codex_guard_hook(path: Path, changed: bool) -> None:
    if changed:
        console.print(f"Deployed Codex sourcebook guard hook in [bold green]{path}[/bold green]")
    else:
        console.print(f"[bold yellow]{path}[/bold yellow] already has the current Codex sourcebook guard hook")


def _report_skill(path: Path, changed: bool) -> None:
    if changed:
        console.print(f"Deployed [bold green]{path}[/bold green]")
    else:
        console.print(f"[bold yellow]{path}[/bold yellow] already up to date")


def _show_splash() -> None:
    title = Text(TITLE, style="bold magenta", justify="center")
    subtitle = Text(SUBTITLE, style="italic cyan", justify="center")
    console.print(Panel(Group(title, subtitle), border_style="magenta", padding=(1, 4)))
