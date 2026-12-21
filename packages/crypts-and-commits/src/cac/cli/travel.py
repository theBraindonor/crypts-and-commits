import typer
from rich.console import Console

from cac.cli.common import CURSOR_HELP, fail, fitted, print_body
from cac.core import budget as budget_core
from cac.core import travel as travel_core
from cac.core import wanderer as wanderer_core
from cac.core.git_utils import GitIdentityError
from cac.core.paths import resolve_project_root

app = typer.Typer(
    help=(
        "Manage travels - append-only run logs of wanderer runs, stored directly in the archive. "
        "Start a travel for an enabled wanderer, then log progress to it. Travels have no update, "
        "delete, archive or finish command: a travel's outcome is the quests whose run_log names it."
    )
)
console = Console()

_NOT_FOUND = (travel_core.TravelNotFoundError, travel_core.InvalidTravelNameError)


@app.command("start")
def start_travel(
    wanderer: str = typer.Argument(..., help="Enabled wanderer setting out."),
    run_commit: str = typer.Option(
        ..., "--run-commit", help="Commit the run starts from: a 7-64 character hexadecimal git hash."
    ),
    message: str | None = typer.Option(
        None, "--message", "-m", help="Text of the first Started entry; defaults to the wanderer and commit."
    ),
) -> None:
    """Start a travel for an enabled wanderer, named <wanderer>-<UTC start timestamp>, with a first
    Started log entry."""
    try:
        name = travel_core.start_travel(resolve_project_root(), wanderer, run_commit, message)
    except (
        wanderer_core.WandererNotFoundError,
        wanderer_core.InvalidWandererNameError,
        travel_core.WandererNotEnabledError,
        travel_core.InvalidRunCommitError,
        travel_core.TravelAlreadyExistsError,
        travel_core.InvalidTravelNameError,
        GitIdentityError,
    ) as exc:
        fail(console, str(exc))

    console.print(f"Started travel [bold green]{name}[/bold green]")


@app.command("log")
def log_progress(
    name: str = typer.Argument(..., help="Travel name to append to."),
    message: str = typer.Option(..., "--message", "-m", help="Nonblank progress entry."),
) -> None:
    """Append a Progress entry to a travel's log, even if its wanderer was since disabled or deleted."""
    try:
        travel_core.log_progress(resolve_project_root(), name, message)
    except (*_NOT_FOUND, travel_core.EmptyTravelMessageError, GitIdentityError) as exc:
        fail(console, str(exc))

    console.print(f"Logged progress on travel [bold]{name}[/bold].")


@app.command("get")
def get_travel(
    name: str = typer.Argument(..., help="Travel name to show."),
    cursor: str | None = typer.Option(None, "--cursor", help=CURSOR_HELP),
) -> None:
    """Show a travel's frontmatter and log; long logs continue with --cursor."""
    try:
        payload = travel_core.get_payload(resolve_project_root(), name)
    except _NOT_FOUND as exc:
        fail(console, str(exc))
    response = fitted(console, lambda: budget_core.fit_response(payload, cursor, "travel_get"))

    for key, value in response["metadata"].items():
        console.print(f"[bold]{key}[/bold]:", end=" ")
        console.print(str(value), markup=False)
    console.print()
    print_body(console, response)


@app.command("list")
def list_travels(
    wanderer: str | None = typer.Option(None, "--wanderer", "-w", help="Only travels of this wanderer name."),
    cursor: str | None = typer.Option(None, "--cursor", help="Resume from a previous page's cursor."),
) -> None:
    """List travel names sorted by name, optionally for one wanderer, paged under the response budget."""
    root = resolve_project_root()
    if not travel_core.list_travels(root, wanderer):
        console.print("No travels found.")
        return

    try:
        page = travel_core.page_travels(root, cursor, wanderer)
    except budget_core.InvalidCursorError as exc:
        fail(console, str(exc))

    for name in page.items:
        console.print(name, markup=False)
    if page.next_cursor is not None:
        console.print(f"[dim]More results - pass --cursor {page.next_cursor} to continue.[/dim]")
