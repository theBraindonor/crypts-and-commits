from collections.abc import Callable
from pathlib import Path

import typer
from rich.console import Console

from cac.cli.common import CURSOR_HELP, edit_markdown, print_body, reference_inputs, resolve_body_input
from cac.core import quest as quest_core
from cac.core import references
from cac.core.git_utils import GitIdentityError
from cac.core.paths import resolve_project_root

app = typer.Typer(
    help="Capture and triage backlog quests offered by wanderers.",
    context_settings={"help_option_names": ["-h", "--help"]},
)
console = Console()

_ORIGIN_HELP = "Who or what offered the quest, in any words."
_WANDERER_HELP = "Optional wanderer that offered the quest, as free text; omitted clears it on update."
_RUN_COMMIT_HELP = "Optional 7-64 character hexadecimal git hash the run started from; omitted clears it on update."
_RUN_LOG_HELP = "Optional free-text reference to the run's log; omitted clears it on update."


def _call(operation: Callable, *args, **kwargs):
    try:
        return operation(*args, **kwargs)
    except (ValueError, OSError, GitIdentityError) as exc:
        console.print(str(exc), markup=False)
        raise typer.Exit(code=1) from exc


@app.command("list")
@reference_inputs("quest")
def list_quests(
    cursor: str | None = typer.Option(None, "--cursor"),
    include_archived: bool = typer.Option(False, "--include-archived"),
    status: str | None = typer.Option(
        None, "--status", help="Only quests with this status: open, promoted, dismissed."
    ),
) -> None:
    """List canonical quest names, optionally filtered by status; ordering does not imply priority."""
    root = resolve_project_root()
    names = _call(quest_core.list_quests, root, include_archived=include_archived, status=status)
    page = _call(references.identity_page, root, "quest", names, cursor)
    console.print(references.encoded({"identities": page["identities"]}), markup=False, soft_wrap=True)
    for name in page["items"]:
        console.print(name, markup=False)
    if page["next_cursor"] is not None:
        console.print(f"Next cursor: {page['next_cursor']}", markup=False)


@app.command("get")
@reference_inputs("quest")
def get_quest(
    name: str = typer.Argument(...),
    cursor: str | None = typer.Option(None, "--cursor", help=CURSOR_HELP),
) -> None:
    """Show quest metadata, summary, and a budgeted body; long bodies continue with --cursor."""
    root = resolve_project_root()
    payload = _call(quest_core.get_payload, root, name)
    response = _call(references.get_response, root, "quest", payload, name, cursor)
    for key, value in response["metadata"].items():
        console.print(f"{key}: {value}", markup=False)
    console.print(f"summary: {response['summary']}", markup=False)
    console.print()
    print_body(console, response)


def _body_write(
    name: str,
    body: str | None,
    body_file: str | None,
    summary: str,
    origin: str,
    run: dict[str, str | None],
    *,
    update: bool,
) -> None:
    root = resolve_project_root()
    content = resolve_body_input(body, body_file)
    if content is None:
        initial = _call(quest_core.read_metadata, root, name)[1] if update else quest_core.template_body()
        content = edit_markdown(initial)
    operation = quest_core.update_quest if update else quest_core.create_quest
    path = _call(operation, root, name, content, summary, origin, **run)
    console.print(str(path), markup=False)


@app.command("create")
@reference_inputs("quest", create=True)
def create_quest(
    name: str = typer.Argument(..., help="New literal canonical quest name; never allocated or resolved."),
    body: str | None = typer.Option(
        None, "--body", "-b", help="Markdown body; opens editor if neither body option is supplied."
    ),
    body_file: str | None = typer.Option(
        None, "--body-file", help="Read Markdown from a UTF-8 file; conflicts with --body."
    ),
    summary: str = typer.Option(..., "--summary", "-s"),
    origin: str = typer.Option(..., "--origin", "-o", help=_ORIGIN_HELP),
    wanderer: str | None = typer.Option(None, "--wanderer", "-w", help=_WANDERER_HELP),
    run_commit: str | None = typer.Option(None, "--run-commit", help=_RUN_COMMIT_HELP),
    run_log: str | None = typer.Option(None, "--run-log", help=_RUN_LOG_HELP),
) -> None:
    """Create an open quest with body, routing summary, free-text origin and optional run details
    (wanderer, run commit, run log), never validated against other records."""
    run = {"wanderer": wanderer, "run_commit": run_commit, "run_log": run_log}
    _body_write(name, body, body_file, summary, origin, run, update=False)


@app.command("update")
@reference_inputs("quest")
def update_quest(
    name: str = typer.Argument(...),
    body: str | None = typer.Option(
        None, "--body", "-b", help="Markdown body; opens editor if neither body option is supplied."
    ),
    body_file: str | None = typer.Option(
        None, "--body-file", help="Read Markdown from a UTF-8 file; conflicts with --body."
    ),
    summary: str = typer.Option(..., "--summary", "-s"),
    origin: str = typer.Option(..., "--origin", "-o", help=_ORIGIN_HELP),
    wanderer: str | None = typer.Option(None, "--wanderer", "-w", help=_WANDERER_HELP),
    run_commit: str | None = typer.Option(None, "--run-commit", help=_RUN_COMMIT_HELP),
    run_log: str | None = typer.Option(None, "--run-log", help=_RUN_LOG_HELP),
) -> None:
    """Replace an open quest's body, summary, origin and run details together; a run detail left out
    is cleared."""
    run = {"wanderer": wanderer, "run_commit": run_commit, "run_log": run_log}
    _body_write(name, body, body_file, summary, origin, run, update=True)


@app.command("promote")
@reference_inputs("quest")
def promote(
    name: str = typer.Argument(...),
    boss: str = typer.Argument(..., help="Existing unassigned proposed/available boss name or short reference."),
    message: str | None = typer.Option(None, "--message", "-m", help="Optional promotion note."),
) -> None:
    """Link an open quest to an existing unassigned boss; the boss record is never written."""
    path: Path = _call(quest_core.promote, resolve_project_root(), name, boss, message)
    console.print(str(path), markup=False)


@app.command("dismiss")
@reference_inputs("quest")
def dismiss(
    name: str = typer.Argument(...),
    message: str = typer.Option(..., "--message", "-m", help="Required dismissal reason."),
) -> None:
    """Dismiss an open quest with a required reason."""
    path: Path = _call(quest_core.dismiss, resolve_project_root(), name, message)
    console.print(str(path), markup=False)


@app.command("reopen")
@reference_inputs("quest")
def reopen(
    name: str = typer.Argument(...),
    message: str = typer.Option(..., "--message", "-m", help="Required reason for reopening."),
) -> None:
    """Return an unarchived promoted or dismissed quest to open, clearing its boss link and keeping its
    run details."""
    path: Path = _call(quest_core.reopen, resolve_project_root(), name, message)
    console.print(str(path), markup=False)


@app.command("archive")
@reference_inputs("quest")
def archive_quest(name: str = typer.Argument(...)) -> None:
    """Archive a promoted or dismissed quest; its name stays reserved and readable."""
    path: Path = _call(quest_core.archive_quest, resolve_project_root(), name)
    console.print(str(path), markup=False)


@app.command("renumber")
@reference_inputs("quest")
def renumber(
    name: str = typer.Argument(...),
    new_name: str = typer.Argument(..., help="New unused literal canonical name; never allocated or resolved."),
) -> None:
    """Rename a live open or dismissed quest; promoted quests keep their number."""
    path: Path = _call(quest_core.renumber, resolve_project_root(), name, new_name)
    console.print(str(path), markup=False)
