from typing import Annotated

import typer
from rich.console import Console

from cac.cli.common import CURSOR_HELP, edit_markdown, fail, fitted, print_body, resolve_body_input
from cac.core import budget as budget_core
from cac.core import region as region_core
from cac.core import wanderer as wanderer_core
from cac.core.git_utils import GitIdentityError
from cac.core.paths import resolve_project_root

app = typer.Typer(
    help=(
        "Manage wanderers - definitions of tightly scoped, mostly autonomous workloads, each bounded "
        "to one or more regions that dictate where it may wander. A new wanderer starts disabled. "
        "Wanderers are created, updated and deleted like regions and are never archived."
    )
)
console = Console()

_NOT_FOUND = (wanderer_core.WandererNotFoundError, wanderer_core.InvalidWandererNameError)


@app.command("get")
def get_wanderer(
    name: str = typer.Argument(..., help="Wanderer name to show."),
    cursor: str | None = typer.Option(None, "--cursor", help=CURSOR_HELP),
) -> None:
    """Show a wanderer's frontmatter (with its memory, if any), summary and body; long bodies continue with --cursor."""
    try:
        payload = wanderer_core.get_payload(resolve_project_root(), name)
    except _NOT_FOUND as exc:
        fail(console, str(exc))
    response = fitted(console, lambda: budget_core.fit_response(payload, cursor, "wanderer_get"))
    metadata, summary = response["metadata"], response["summary"]

    # Frontmatter keys/values are CLI-rendered; the summary and body are stored content, so they are
    # printed with markup=False to keep bracketed text intact.
    for key, value in metadata.items():
        console.print(f"[bold]{key}[/bold]:", end=" ")
        console.print(str(value), markup=False)
    console.print("[bold]summary[/bold]:", end=" ")
    console.print(summary, markup=False)
    console.print()
    print_body(console, response)


@app.command("list")
def list_wanderers(
    cursor: str | None = typer.Option(None, "--cursor", help="Resume from a previous page's cursor."),
) -> None:
    """List the wanderers in the sourcebook, paged under the response budget."""
    root = resolve_project_root()
    if not wanderer_core.list_wanderers(root):
        console.print("No wanderers found.")
        return

    try:
        page = wanderer_core.page_wanderers(root, cursor)
    except budget_core.InvalidCursorError as exc:
        fail(console, str(exc))

    for name in page.items:
        console.print(name, markup=False)
    if page.next_cursor is not None:
        console.print(f"[dim]More results - pass --cursor {page.next_cursor} to continue.[/dim]")


@app.command("create")
def create_wanderer(
    name: str = typer.Argument(..., help="Wanderer name (letters, numbers, underscores, hyphens, periods)."),
    regions: Annotated[
        list[str] | None,
        typer.Option(
            "--region", "-r", help="Region the wanderer may wander. Repeat for more; at least one is required."
        ),
    ] = None,
    body: str | None = typer.Option(
        None, "--body", "-b", help="Markdown body. Opens an editor if neither body option is supplied."
    ),
    body_file: str | None = typer.Option(
        None, "--body-file", metavar="PATH", help="UTF-8 body file; cannot be combined with --body/-b."
    ),
    summary: str | None = typer.Option(
        None, "--summary", "-s", help="Short routing summary (max 500 characters). Required alongside the body."
    ),
) -> None:
    """Create a disabled wanderer bounded to one or more existing regions."""
    if summary is None:
        fail(console, "A summary is required: pass --summary/-s so the new body is stored with a current summary.")
    if not regions:
        fail(console, "At least one region is required: pass --region/-r (repeat for more).")

    body = resolve_body_input(body, body_file)
    content = body if body is not None else edit_markdown(wanderer_core.template_body())

    try:
        path = wanderer_core.create_wanderer(resolve_project_root(), name, content, summary, regions)
    except (
        wanderer_core.InvalidWandererNameError,
        wanderer_core.WandererAlreadyExistsError,
        wanderer_core.WandererRegionRequiredError,
        wanderer_core.SummaryTooLongError,
        region_core.RegionNotFoundError,
        region_core.InvalidRegionNameError,
        GitIdentityError,
    ) as exc:
        fail(console, str(exc))

    console.print(f"Created [bold green]{path}[/bold green]")


@app.command("update")
def update_wanderer(
    name: str = typer.Argument(..., help="Wanderer name to update."),
    body: str | None = typer.Option(
        None, "--body", "-b", help="Markdown body. Opens an editor if neither body option is supplied."
    ),
    body_file: str | None = typer.Option(
        None, "--body-file", metavar="PATH", help="UTF-8 body file; cannot be combined with --body/-b."
    ),
    summary: str | None = typer.Option(
        None, "--summary", "-s", help="Short routing summary (max 500 characters). Required alongside the body."
    ),
) -> None:
    """Replace an existing wanderer's body and summary together."""
    if summary is None:
        fail(console, "A summary is required: pass --summary/-s so the edited body is stored with a current summary.")

    try:
        current = wanderer_core.read_wanderer(resolve_project_root(), name)
    except _NOT_FOUND as exc:
        fail(console, str(exc))

    body = resolve_body_input(body, body_file)
    content = body if body is not None else edit_markdown(current.body)

    try:
        path = wanderer_core.update_wanderer(resolve_project_root(), name, content, summary)
    except (wanderer_core.SummaryTooLongError, GitIdentityError) as exc:
        fail(console, str(exc))

    console.print(f"Updated [bold green]{path}[/bold green]")


@app.command("delete")
def delete_wanderer(
    name: str = typer.Argument(..., help="Wanderer name to delete."),
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip the confirmation prompt."),
) -> None:
    """Delete a wanderer file. No record links to a wanderer; quests name one only as free text."""
    if not yes:
        typer.confirm(f"Delete wanderer {name!r}?", abort=True)

    try:
        path = wanderer_core.delete_wanderer(resolve_project_root(), name)
    except _NOT_FOUND as exc:
        fail(console, str(exc))

    console.print(f"Deleted [bold green]{path}[/bold green]")


@app.command("enable")
def enable_wanderer(
    name: str = typer.Argument(..., help="Wanderer name to enable."),
) -> None:
    """Enable a wanderer so it may be sent out."""
    _set_enabled(name, True)
    console.print(f"Enabled [bold]{name}[/bold].")


@app.command("disable")
def disable_wanderer(
    name: str = typer.Argument(..., help="Wanderer name to disable."),
) -> None:
    """Disable a wanderer so it is not sent out."""
    _set_enabled(name, False)
    console.print(f"Disabled [bold]{name}[/bold].")


@app.command("set-memory")
def set_memory(
    name: str = typer.Argument(..., help="Wanderer whose memory to replace."),
    body: str | None = typer.Option(
        None, "--body", "-b", help="Memory text. Opens an editor if neither body option is supplied."
    ),
    body_file: str | None = typer.Option(
        None, "--body-file", metavar="PATH", help="UTF-8 memory file; cannot be combined with --body/-b."
    ),
) -> None:
    """Replace a wanderer's whole memory - short notes for its next run (max 1000 characters after
    surrounding whitespace is dropped). Blank text clears it. The wanderer's definition does not
    change, and setting the stored text again changes nothing."""
    root = resolve_project_root()
    try:
        current = wanderer_core.read_memory(root, name)
    except _NOT_FOUND as exc:
        fail(console, str(exc))

    body = resolve_body_input(body, body_file)
    memory = body if body is not None else edit_markdown(current or "")

    try:
        stored = wanderer_core.set_memory(root, name, memory)
    except (wanderer_core.MemoryTooLongError, GitIdentityError) as exc:
        fail(console, str(exc))

    console.print(f"Memory of wanderer [bold]{name}[/bold] is {'set' if stored else 'cleared'}.")


@app.command("assign-region")
def assign_region(
    name: str = typer.Argument(..., help="Wanderer name."),
    region: str = typer.Argument(..., help="Existing region the wanderer may wander."),
) -> None:
    """Add a region the wanderer may wander (recorded only on the wanderer). Already assigned is a no-op."""
    try:
        wanderer_core.assign_region(resolve_project_root(), name, region)
    except (*_NOT_FOUND, region_core.RegionNotFoundError, region_core.InvalidRegionNameError, GitIdentityError) as exc:
        fail(console, str(exc))

    console.print(f"Assigned region [bold]{region}[/bold] to wanderer [bold]{name}[/bold].")


@app.command("unassign-region")
def unassign_region(
    name: str = typer.Argument(..., help="Wanderer name."),
    region: str = typer.Argument(..., help="Region to remove from the wanderer."),
) -> None:
    """Remove a region from the wanderer. Not assigned is a no-op; removing the last region is refused."""
    try:
        wanderer_core.unassign_region(resolve_project_root(), name, region)
    except (
        *_NOT_FOUND,
        wanderer_core.WandererRegionRequiredError,
        region_core.InvalidRegionNameError,
        GitIdentityError,
    ) as exc:
        fail(console, str(exc))

    console.print(f"Unassigned region [bold]{region}[/bold] from wanderer [bold]{name}[/bold].")


def _set_enabled(name: str, enabled: bool) -> None:
    try:
        wanderer_core.set_enabled(resolve_project_root(), name, enabled)
    except (*_NOT_FOUND, GitIdentityError) as exc:
        fail(console, str(exc))
