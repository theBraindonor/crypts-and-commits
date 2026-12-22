---
assigned_lore:
- cli-mcp-parity
- console-best-practices
- skills-authored-only-in-templates
- workflow-doc-source-of-truth
name: crypts-and-commits
path: packages/crypts-and-commits
summary: 'Core `cac` Python package, console script and MCP server - the project''s
  deliverable at `packages/crypts-and-commits`. Python >=3.11 in a uv workspace (run
  commands from the repo root). Typer CLI, MCP server, python-frontmatter, importlib.resources
  for packaged templates/docs, pytest+CliRunner, ruff (line-length 120, workspace
  root). Architecture rule: `cli/` and `mcp/` modules are thin wrappers and all domain
  logic lives in `core/`. Tests mirror `src/cac/`.'
updated_by: John Hoff
updated_on: '2026-12-22T21:48:06Z'
---

# Crypts and Commits (core library)

The core `cac` Python package, its console script and its MCP server - the deliverable of this project. Everything a developer or agent needs to know before touching code under this path.

## Tech stack / tooling

- **Python** >=3.11 (development runs on 3.14, pinned by `.python-version`; `uv run nox` covers 3.11–3.14), managed as part of a **uv workspace** (`[tool.uv.workspace]` in the repo root `pyproject.toml`, locked in `uv.lock`) and built with the `uv_build` backend. Run all commands from the repository root, not this package's directory.
- **Typer** for the CLI (`cac/cli/`), one sub-`Typer` app per domain module, registered in `cli/app.py`.
- **MCP server** (`cac/mcp/`), one `@mcp.tool()` module per domain, wired into `mcp/server.py`'s `_TOOL_MODULES`; the primary agent interface, with the CLI as fallback (see `cli-mcp-parity`).
- **`python-frontmatter`** for YAML-frontmatter markdown files, via shared helpers in `core/frontmatter_utils.py` (`write_post`, `toggle_list_attribute`).
- **`importlib.resources`** to load packaged templates and docs from `core/templates/` - this is what makes them ship inside the built wheel; never load them via a raw filesystem path.
- **pytest**, using `typer.testing.CliRunner` plus `tmp_path`/`monkeypatch.chdir` fixtures for CLI tests. Tests under `tests/` mirror `src/cac/`, split into `core/`, `cli/` and `mcp/`.
- **ruff** for lint and format, `line-length = 120`, configured once at the workspace root (this package has no `[tool.ruff]` of its own).

## Architecture rule

`cac/cli/` and `cac/mcp/` modules are thin wrappers only - argument parsing, calling into `core`, and printing or returning output. All real domain logic lives in `cac/core/`, one module per concept (`world.py`, `lore.py`, `region.py`, `boss.py`, `campaign.py`, `encounter.py`, `rumor.py`, `quest.py`, `ruling.py`, `wanderer.py`, `travel.py`, `prime.py`, `docs.py`), with supporting modules for boss candidates/provenance, campaign membership and boss coupling, short references, the search index, response budgets and recovery.

## Commands

- `uv sync` - install workspace packages and the default dev-dependency groups.
- `uv run pytest -q` - full test suite.
- `uv run ruff check .` / `uv run ruff format .` - lint / format.
- `uv run cac <command> --help` - exercise the CLI directly.
- `uv run python packages/crypts-and-commits/tools/mutant_check.py` - check whether the tests notice one mutation of a `cac.core` module. It covers this package only: `demo-api` and `demo-ui` are never mutated, copied or tested, and its full check means this package's own suite. The project's shared Claude Code settings pre-approve it for every session, but it runs the replacement text as Python with the developer's own access and its disposable copy is not a sandbox. Use only small logic changes that add no file, network, process or environment operations. One exception: a campaign encounter may use a mutation that writes a file when the finding is itself about an unwanted write. The encounter's plan must name the exact mutation, which may write only by calling existing `cac` functions on the folder the test passes in, and every test that reaches the changed code must first be confirmed to use a temporary folder. Wanderer runs never use this exception.
