"""Check whether the crypts-and-commits tests notice one mutation of one cac.core module.

Every check copies the package to a temporary directory, changes only that copy, runs the tests
there and removes it. The checkout is never written to. Run from the repository root:

    uv run python packages/crypts-and-commits/tools/mutant_check.py baseline rumor
    uv run python packages/crypts-and-commits/tools/mutant_check.py check rumor --old=TEXT --new=TEXT --full

One JSON object goes to stdout. Its "result" is one of:

    survived  no selected test failed and every part ran to the end
    killed    at least one test failed or errored
    broken    the tests could not run properly, for example an import or collection error
    timeout   a part exceeded its time limit

The exit code is 0 for any of these results, and 2 for refused input or a script error.
Run a baseline first: "killed" means nothing if the unchanged tests already fail.
"""

import argparse
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
PACKAGE = Path("packages/crypts-and-commits")
COPIED_FILES = (Path("pyproject.toml"), PACKAGE / "pyproject.toml", PACKAGE / "README.md")
COPIED_DIRS = (PACKAGE / "src", PACKAGE / "tests", PACKAGE / "tools")

MODULE_TIMEOUT = 120.0
FULL_PART_TIMEOUT = 300.0
MAX_PARTS = 8
OUTPUT_LIMIT = 3000
# Outside the range pytest uses for its own exit codes.
WRONG_LOCATION_EXIT = 97
# The most serious part decides, so an incomplete run is never reported as a clean result.
PRECEDENCE = ("broken", "timeout", "killed", "survived")

PLUGIN_NAME = "_mutant_check_plugin"
# Runs inside each test process. The location check happens on import, before any conftest is loaded.
# find_spec does not execute the target, so a mutation that breaks its import is left for pytest to report.
PLUGIN_SOURCE = f"""
import importlib.util
import json
import os
import sys
from pathlib import Path

_src = Path(os.environ["MUTANT_CHECK_SRC"]).resolve()
for _name in ("cac", "cac.core." + os.environ["MUTANT_CHECK_MODULE"]):
    _spec = importlib.util.find_spec(_name)
    _origin = _spec.origin if _spec else None
    if _origin is None or not Path(_origin).resolve().is_relative_to(_src):
        print(f"{{_name}} would load from {{_origin}}, not from the copy at {{_src}}", file=sys.stderr, flush=True)
        os._exit({WRONG_LOCATION_EXIT})

_report = {{"passed": 0, "skipped": 0, "failed": [], "errors": []}}


def pytest_collectreport(report):
    if report.failed:
        _report["errors"].append(report.nodeid)


def pytest_runtest_logreport(report):
    if report.failed:
        _report["failed" if report.when == "call" else "errors"].append(report.nodeid)
    elif report.skipped:
        _report["skipped"] += 1
    elif report.when == "call":
        _report["passed"] += 1


def pytest_sessionfinish(session, exitstatus):
    Path(os.environ["MUTANT_CHECK_REPORT"]).write_text(json.dumps(_report), encoding="utf-8")
"""


class CheckError(Exception):
    """Refused input, or a problem with the check itself rather than with the mutation."""


def find_module(root: Path, module: str) -> tuple[Path, Path]:
    """Return the module's source and matching test file, relative to the repository root."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", module):
        raise CheckError(f"Invalid module {module!r}: give the plain name of a module in cac.core, such as 'rumor'.")
    source = PACKAGE / "src" / "cac" / "core" / f"{module}.py"
    tests = PACKAGE / "tests" / "core" / f"test_{module}.py"
    if not (root / source).is_file():
        raise CheckError(f"No module {module!r} in cac.core ({source.as_posix()} does not exist).")
    if not (root / tests).is_file():
        raise CheckError(f"Module {module!r} has no matching test file ({tests.as_posix()} does not exist).")
    return source, tests


def mutate(source: str, old: str, new: str) -> str:
    """Replace the single occurrence of `old`, refusing anything ambiguous, empty or unparsable."""
    old, new = (text.replace("\r\n", "\n") for text in (old, new))
    if not old:
        raise CheckError("The text to replace is empty.")
    if old == new:
        raise CheckError("The replacement changes nothing.")
    first = source.find(old)
    if first == -1:
        raise CheckError("The text to replace does not occur in the module.")
    # Searching from the next character also catches overlapping occurrences, unlike str.count.
    if source.find(old, first + 1) != -1:
        raise CheckError("The text to replace occurs more than once; include more surrounding text.")
    mutated = source[:first] + new + source[first + len(old) :]
    try:
        compile(mutated, "<mutant>", "exec", dont_inherit=True)
    except (SyntaxError, ValueError) as error:
        raise CheckError(f"The mutated module is not valid Python: {error}") from error
    return mutated


def make_copy(root: Path, copy: Path) -> None:
    for relative in COPIED_DIRS:
        shutil.copytree(root / relative, copy / relative, ignore=shutil.ignore_patterns("__pycache__", ".*_cache"))
    for relative in COPIED_FILES:
        shutil.copy2(root / relative, copy / relative)


def remove_tree(path: Path) -> str | None:
    """Remove the temporary directory, returning an error message if part of it remains."""
    for attempt in range(5):
        shutil.rmtree(path, ignore_errors=True)
        if not path.exists():
            return None
        # Tests create Git repositories, whose object files are read-only and block removal on Windows.
        for item in path.rglob("*"):
            if not item.is_symlink():
                try:
                    item.chmod(stat.S_IRWXU)
                except OSError:
                    pass
        time.sleep(0.1 * attempt)
    return f"Could not remove the temporary directory {path}"


def full_suite_parts(copy: Path, count: int) -> list[list[str]]:
    """Split every test file into at most `count` parts of similar total file size."""
    tests = copy / PACKAGE / "tests"
    files = {path for pattern in ("test_*.py", "*_test.py") for path in tests.rglob(pattern)}
    parts: list[list[str]] = [[] for _ in range(max(1, min(count, len(files))))]
    sizes = [0] * len(parts)
    for path in sorted(files, key=lambda item: (-item.stat().st_size, item.as_posix())):
        smallest = sizes.index(min(sizes))
        parts[smallest].append(path.relative_to(copy).as_posix())
        sizes[smallest] += path.stat().st_size
    return parts


def part_count() -> int:
    """Half the logical processors, at most eight, so a full check leaves room for other work."""
    return max(1, min(MAX_PARTS, (os.cpu_count() or 2) // 2))


# Bytecode stays on: without it a full check took about three times as long on Windows. It cannot go
# stale, because the copy starts with no caches and is mutated before any test process starts.
DROPPED_VARIABLES = ("PYTEST_ADDOPTS", "PYTEST_PLUGINS", "PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX")


def test_environment(work: Path, copy: Path, module: str, report: Path) -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if key not in DROPPED_VARIABLES}
    source = copy / PACKAGE / "src"
    inherited = env.get("PYTHONPATH")
    env["PYTHONPATH"] = os.pathsep.join([str(source), str(work / "plugin"), *([inherited] if inherited else [])])
    # The package's tests need no third-party pytest plugins, and loading them doubles pytest's startup time.
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    env["MUTANT_CHECK_SRC"] = str(source)
    env["MUTANT_CHECK_MODULE"] = module
    env["MUTANT_CHECK_REPORT"] = str(report)
    return env


def stop_tree(process: subprocess.Popen) -> None:
    """End a test process together with everything it started."""
    if process.poll() is None:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True, check=False)
        else:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        if process.poll() is None:
            process.kill()
    process.wait()


def classify(exit_code: int, report: dict[str, Any] | None) -> str:
    """Classify one finished part from pytest's exit code and the plugin's report.

    The report is written only when the session finishes, so a process that ended early is never
    taken for a pass, or for a failing test because it happened to exit with 1.
    """
    if report is not None and exit_code == 0:
        return "survived"
    if report is not None and exit_code == 1 and (report["failed"] or report["errors"]):
        return "killed"
    return "broken"


def _start_part(work: Path, copy: Path, module: str, index: int, files: list[str]) -> subprocess.Popen:
    command = [sys.executable, "-m", "pytest", "-q", "-p", PLUGIN_NAME, "-p", "no:cacheprovider"]
    command += [f"--basetemp={work / f'tmp{index}'}", *files]
    # A file, not a pipe: a leftover grandchild holding a pipe open would block the script.
    with (work / f"output{index}.txt").open("wb") as output:
        return subprocess.Popen(
            command,
            cwd=copy,
            env=test_environment(work, copy, module, work / f"report{index}.json"),
            stdin=subprocess.DEVNULL,
            stdout=output,
            stderr=subprocess.STDOUT,
            start_new_session=os.name != "nt",
        )


def run_parts(work: Path, copy: Path, module: str, parts: list[list[str]], timeout: float) -> list[dict[str, Any]]:
    """Run every part at the same time and return one outcome for each."""
    (work / "plugin").mkdir()
    (work / "plugin" / f"{PLUGIN_NAME}.py").write_text(PLUGIN_SOURCE, encoding="utf-8")
    running: dict[int, tuple[subprocess.Popen, float]] = {}
    outcomes: dict[int, dict[str, Any]] = {}
    try:
        for index, files in enumerate(parts):
            running[index] = (_start_part(work, copy, module, index, files), time.monotonic() + timeout)
        while running:
            for index, (process, deadline) in list(running.items()):
                exit_code = process.poll()
                if exit_code is None and time.monotonic() < deadline:
                    continue
                stop_tree(process)
                del running[index]
                outcomes[index] = _outcome(work, index, exit_code)
            time.sleep(0.05)
    finally:
        for process, _ in running.values():
            stop_tree(process)
    return [outcomes[index] for index in range(len(parts))]


def _outcome(work: Path, index: int, exit_code: int | None) -> dict[str, Any]:
    """Describe one part; an exit code of None means it was stopped at its time limit."""
    output = (work / f"output{index}.txt").read_text(encoding="utf-8", errors="replace").strip()
    if exit_code == WRONG_LOCATION_EXIT:
        raise CheckError(f"The tests would not use the copy: {output[-OUTPUT_LIMIT:]}")
    path = work / f"report{index}.json"
    report = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
    result = "timeout" if exit_code is None else classify(exit_code, report)
    return {"result": result, "report": report, "output": output}


def summarize(outcomes: list[dict[str, Any]]) -> dict[str, Any]:
    result = min((outcome["result"] for outcome in outcomes), key=PRECEDENCE.index)
    reports = [outcome["report"] for outcome in outcomes if outcome["report"]]
    failed = sorted(name for report in reports for name in report["failed"])
    errors = sorted(name for report in reports for name in report["errors"])
    summary = {
        "result": result,
        "passed": sum(report["passed"] for report in reports),
        "failed": len(failed),
        "errors": len(errors),
        "skipped": sum(report["skipped"] for report in reports),
        "failing_tests": failed,
        "erroring_tests": errors,
    }
    if result in ("broken", "timeout"):
        summary["output"] = next(o["output"] for o in outcomes if o["result"] == result)[-OUTPUT_LIMIT:]
    return summary


def run_check(
    root: Path,
    module: str,
    replacement: tuple[str, str] | None = None,
    *,
    full: bool = False,
    timeout: float | None = None,
) -> dict[str, Any]:
    """Test one mutation, or the unchanged module when there is no replacement."""
    started = time.monotonic()
    source, tests = find_module(root, module)
    mutated = mutate((root / source).read_text(encoding="utf-8"), *replacement) if replacement else None
    if timeout is None:
        timeout = FULL_PART_TIMEOUT if full else MODULE_TIMEOUT
    work = Path(tempfile.mkdtemp(prefix="mutant-check-")).resolve()
    cleanup_error = None
    try:
        copy = work / "copy"
        make_copy(root, copy)
        if mutated is not None:
            (copy / source).write_text(mutated, encoding="utf-8", newline="\n")
        parts = full_suite_parts(copy, part_count()) if full else [[tests.as_posix()]]
        summary = summarize(run_parts(work, copy, module, parts, timeout))
    finally:
        cleanup_error = remove_tree(work)
        if cleanup_error:
            print(cleanup_error, file=sys.stderr)
    return {
        "module": module,
        "mode": "check" if replacement else "baseline",
        "scope": "full" if full else "module",
        **summary,
        "parts": len(parts),
        "seconds": round(time.monotonic() - started, 1),
        **({"cleanup_error": cleanup_error} if cleanup_error else {}),
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    baseline = commands.add_parser("baseline", help="run the tests without a mutation")
    check = commands.add_parser("check", help="run the tests against one mutation")
    for command in (baseline, check):
        command.add_argument("module", help="module in cac.core, such as 'rumor'; it needs a matching test file")
        command.add_argument("--full", action="store_true", help="run the whole crypts-and-commits suite, in parts")
        command.add_argument(
            "--timeout",
            type=float,
            metavar="SECONDS",
            help=f"time limit (default {MODULE_TIMEOUT:g}, or {FULL_PART_TIMEOUT:g} for each part with --full)",
        )
    check.add_argument(
        "--old", required=True, help="exact text to replace; must occur once (write --old=TEXT if it starts with '-')"
    )
    check.add_argument("--new", required=True, help="replacement text (write --new=TEXT if it starts with '-')")
    return parser


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    args = _parser().parse_args(argv)
    replacement = (args.old, args.new) if args.command == "check" else None
    try:
        result = run_check(root, args.module, replacement, full=args.full, timeout=args.timeout)
    except (CheckError, OSError) as error:
        print(f"mutant_check: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
