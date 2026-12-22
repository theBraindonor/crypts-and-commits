"""Tests for the repository-only mutant_check script, run against tiny fixture packages."""

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "tools" / "mutant_check.py"
SAMPLE = '''"""Sample module."""


def positive(value):
    if value <= 0:
        raise ValueError("not positive")
    return value


def label():
    return "it's \\"quoted\\""


OFFSET = -1
'''
SAMPLE_TESTS = """import pytest
from cac.core import sample


def test_accepts():
    assert sample.positive(1) == 1


def test_rejects():
    with pytest.raises(ValueError):
        sample.positive(0)
"""


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("mutant_check", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mutant_check = _load()


@pytest.fixture
def temp_parent(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Where the script makes its temporary directories, so leftovers are visible."""
    parent = tmp_path / "temp"
    parent.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(parent))
    return parent


@pytest.fixture
def repo(tmp_path: Path, temp_parent: Path) -> Path:
    root = tmp_path / "repo"
    package = root / mutant_check.PACKAGE
    for directory in ("src/cac/core", "tests/core", "tools"):
        (package / directory).mkdir(parents=True)
    (root / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\naddopts = "--import-mode=importlib"\n', encoding="utf-8"
    )
    (package / "pyproject.toml").write_text("", encoding="utf-8")
    (package / "README.md").write_text("", encoding="utf-8")
    (package / "src/cac/__init__.py").write_text("", encoding="utf-8")
    (package / "src/cac/core/__init__.py").write_text("", encoding="utf-8")
    (package / "src/cac/core/sample.py").write_text(SAMPLE, encoding="utf-8")
    (package / "tests/core/test_sample.py").write_text(SAMPLE_TESTS, encoding="utf-8")
    return root


def _add_test(repo: Path, name: str, content: str) -> None:
    path = repo / mutant_check.PACKAGE / "tests" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _replace_tests(repo: Path, content: str) -> None:
    _add_test(repo, "core/test_sample.py", content)


def _hashes(root: Path) -> dict[str, str]:
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in root.rglob("*")
        if path.is_file()
    }


# Results


def test_baseline_survives_and_reports_counts(repo: Path) -> None:
    result = mutant_check.run_check(repo, "sample")

    assert result["result"] == "survived"
    assert (result["mode"], result["scope"], result["parts"]) == ("baseline", "module", 1)
    assert (result["passed"], result["failed"], result["errors"], result["skipped"]) == (2, 0, 0, 0)


def test_covered_mutation_is_killed_and_names_the_test(repo: Path) -> None:
    result = mutant_check.run_check(repo, "sample", ("value <= 0", "value < 0"))

    assert result["result"] == "killed"
    assert result["failing_tests"] == ["packages/crypts-and-commits/tests/core/test_sample.py::test_rejects"]
    assert (result["passed"], result["failed"]) == (1, 1)


def test_uncovered_mutation_survives(repo: Path) -> None:
    result = mutant_check.run_check(repo, "sample", ("not positive", "wrong"))

    assert (result["mode"], result["result"]) == ("check", "survived")


def test_only_the_full_suite_catches_a_gap_in_the_matching_tests(repo: Path) -> None:
    _add_test(
        repo,
        "cli/test_label.py",
        "from cac.core import sample\n\n\ndef test_label():\n    assert 'quoted' in sample.label()\n",
    )
    mutation = ('\\"quoted\\"', "changed")

    assert mutant_check.run_check(repo, "sample", mutation)["result"] == "survived"
    full = mutant_check.run_check(repo, "sample", mutation, full=True)
    assert (full["result"], full["scope"], full["passed"], full["failed"]) == ("killed", "full", 2, 1)


def test_import_error_during_collection_is_broken(repo: Path) -> None:
    result = mutant_check.run_check(repo, "sample", ("OFFSET = -1", "raise RuntimeError('at import')"))

    assert result["result"] == "broken"
    assert "at import" in result["output"]


def test_import_error_in_conftest_is_broken(repo: Path) -> None:
    _add_test(repo, "conftest.py", "from cac.core import sample\n")

    result = mutant_check.run_check(repo, "sample", ("OFFSET = -1", "raise RuntimeError('at import')"))

    assert result["result"] == "broken"
    assert "at import" in result["output"]


def test_no_collected_tests_is_broken(repo: Path) -> None:
    _replace_tests(repo, "")

    assert mutant_check.run_check(repo, "sample")["result"] == "broken"


@pytest.mark.parametrize("exit_code", [0, 1])
def test_process_that_ends_early_is_broken(repo: Path, exit_code: int) -> None:
    _replace_tests(repo, f"import os\n\n\ndef test_exit():\n    os._exit({exit_code})\n")

    assert mutant_check.run_check(repo, "sample")["result"] == "broken"


def test_fixture_error_is_killed_and_counted_as_an_error(repo: Path) -> None:
    _replace_tests(
        repo,
        "import pytest\nfrom cac.core import sample\n\n\n"
        "@pytest.fixture\ndef value():\n    return sample.positive(1)\n\n\n"
        "def test_value(value):\n    assert value == 1\n",
    )

    result = mutant_check.run_check(repo, "sample", ("value <= 0", "value <= 1"))

    assert (result["result"], result["failed"], result["errors"]) == ("killed", 0, 1)
    assert result["erroring_tests"] == ["packages/crypts-and-commits/tests/core/test_sample.py::test_value"]


def test_skipped_tests_are_counted(repo: Path) -> None:
    _replace_tests(repo, SAMPLE_TESTS + "\n\n@pytest.mark.skip\ndef test_later():\n    assert False\n")

    result = mutant_check.run_check(repo, "sample")

    assert (result["result"], result["passed"], result["skipped"]) == ("survived", 2, 1)


def test_timeout_stops_the_whole_process_tree(repo: Path, tmp_path: Path, temp_parent: Path) -> None:
    beat = tmp_path / "beat.txt"
    child = f"import pathlib, time\nwhile True:\n    pathlib.Path({str(beat)!r}).write_text(str(time.time()))\n    time.sleep(0.05)\n"
    _replace_tests(
        repo,
        "import subprocess\nimport sys\nimport time\n\n\ndef test_hangs():\n"
        f"    subprocess.Popen([sys.executable, '-c', {child!r}])\n    time.sleep(60)\n",
    )

    result = mutant_check.run_check(repo, "sample", timeout=4)

    assert result["result"] == "timeout"
    assert result["seconds"] < 30
    assert beat.exists(), "the child process never started, so stopping it was not tested"
    last = beat.read_text()
    time.sleep(0.5)
    assert beat.read_text() == last
    assert list(temp_parent.iterdir()) == []


@pytest.mark.parametrize(
    ("results", "expected"),
    [
        (["survived", "survived"], "survived"),
        (["survived", "killed"], "killed"),
        (["killed", "timeout"], "timeout"),
        (["killed", "timeout", "broken"], "broken"),
    ],
)
def test_most_serious_part_decides(results: list[str], expected: str) -> None:
    report = {"passed": 1, "skipped": 0, "failed": [], "errors": []}
    outcomes = [{"result": result, "report": report, "output": f"output of {result}"} for result in results]

    summary = mutant_check.summarize(outcomes)

    assert summary["result"] == expected
    assert summary["passed"] == len(results)
    assert summary.get("output") == (f"output of {expected}" if expected in ("broken", "timeout") else None)


@pytest.mark.parametrize("exit_code", [2, 3, 4, 5, 6, -9])
def test_unexpected_exit_codes_are_broken(exit_code: int) -> None:
    report = {"passed": 1, "skipped": 0, "failed": ["a"], "errors": []}

    assert mutant_check.classify(exit_code, report) == "broken"


# Refusals


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("missing text", "x", "does not occur"),
        ("return", "yield", "more than once"),
        ("value <= 0", "value <= 0", "changes nothing"),
        ("", "x", "empty"),
        ("value <= 0:", "value <= 0", "not valid Python"),
    ],
)
def test_bad_replacements_are_refused(repo: Path, temp_parent: Path, old: str, new: str, message: str) -> None:
    with pytest.raises(mutant_check.CheckError, match=message):
        mutant_check.run_check(repo, "sample", (old, new))
    assert list(temp_parent.iterdir()) == []


def test_overlapping_occurrences_are_refused() -> None:
    with pytest.raises(mutant_check.CheckError, match="more than once"):
        mutant_check.mutate("x = 111\n", "11", "2")


@pytest.mark.parametrize("module", ["../cli/app", "cac.core.sample", "sample.py", "", "missing"])
def test_modules_outside_core_are_refused(repo: Path, module: str) -> None:
    with pytest.raises(mutant_check.CheckError):
        mutant_check.run_check(repo, module)


def test_module_without_matching_tests_is_refused(repo: Path) -> None:
    (repo / mutant_check.PACKAGE / "src/cac/core/untested.py").write_text("", encoding="utf-8")

    with pytest.raises(mutant_check.CheckError, match="no matching test file"):
        mutant_check.run_check(repo, "untested")


# Isolation


def test_wrong_import_location_is_an_error(
    repo: Path, temp_parent: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    original = mutant_check.test_environment

    def without_copy(work: Path, *args: object) -> dict[str, str]:
        return {**original(work, *args), "PYTHONPATH": str(work / "plugin")}

    monkeypatch.setattr(mutant_check, "test_environment", without_copy)

    assert mutant_check.main(["baseline", "sample"], root=repo) == 2
    captured = capsys.readouterr()
    assert "would not use the copy" in captured.err
    assert captured.out == ""
    assert list(temp_parent.iterdir()) == []


@pytest.mark.parametrize("full", [False, True])
def test_checkout_is_unchanged_and_nothing_is_left_behind(repo: Path, temp_parent: Path, full: bool) -> None:
    before = _hashes(repo)

    mutant_check.run_check(repo, "sample", ("value <= 0", "value < 0"), full=full)

    assert _hashes(repo) == before
    assert list(temp_parent.iterdir()) == []


def test_read_only_files_are_removed(tmp_path: Path) -> None:
    target = tmp_path / "work"
    target.mkdir()
    (target / "object").write_text("x", encoding="utf-8")
    (target / "object").chmod(0o444)

    assert mutant_check.remove_tree(target) is None
    assert not target.exists()


def test_inherited_pytest_options_are_ignored(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYTEST_ADDOPTS", "--collect-only")

    assert mutant_check.run_check(repo, "sample")["passed"] == 2


def test_stale_bytecode_in_the_checkout_cannot_hide_a_mutation(repo: Path) -> None:
    source = repo / mutant_check.PACKAGE / "src"
    subprocess.run([sys.executable, "-m", "compileall", "-q", str(source)], check=True)
    assert list(source.rglob("*.pyc"))

    assert mutant_check.run_check(repo, "sample", ("value <= 0", "value < 0"))["result"] == "killed"


# Splitting


def test_parts_are_balanced_and_cover_every_file_once(repo: Path) -> None:
    for index, size in enumerate((400, 300, 200, 100)):
        _add_test(repo, f"mcp/test_{index}.py", "#" * size)
    tests = repo / mutant_check.PACKAGE / "tests"
    expected = sorted(path.relative_to(repo).as_posix() for path in tests.rglob("test_*.py"))

    parts = mutant_check.full_suite_parts(repo, 2)

    assert sorted(name for part in parts for name in part) == expected
    sizes = [sum((repo / name).stat().st_size for name in part) for part in parts]
    assert max(sizes) - min(sizes) <= 400
    assert len(mutant_check.full_suite_parts(repo, 50)) == len(expected)


@pytest.mark.parametrize(("processors", "expected"), [(None, 1), (1, 1), (4, 2), (16, 8), (64, 8)])
def test_part_count_uses_half_the_processors(
    monkeypatch: pytest.MonkeyPatch, processors: int | None, expected: int
) -> None:
    monkeypatch.setattr(os, "cpu_count", lambda: processors)

    assert mutant_check.part_count() == expected


# Command line


def test_replacement_text_starting_with_a_dash(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert mutant_check.main(["check", "sample", "--old=-1", "--new=-2"], root=repo) == 0
    assert json.loads(capsys.readouterr().out)["result"] == "survived"


def test_multi_line_quoted_text_matches_windows_line_endings(repo: Path) -> None:
    path = repo / mutant_check.PACKAGE / "src/cac/core/sample.py"
    path.write_bytes(SAMPLE.replace("\n", "\r\n").encode())
    old = 'def label():\n    return "it\'s \\"quoted\\""\n'

    result = mutant_check.run_check(repo, "sample", (old, 'def label():\n    return ""\n'))

    assert result["result"] == "survived"


def test_refused_input_exits_2_with_a_message(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert mutant_check.main(["check", "sample", "--old", "nope", "--new", "x"], root=repo) == 2
    assert "does not occur" in capsys.readouterr().err


def test_default_time_limits(repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    limits = []

    def record(work: Path, copy: Path, module: str, parts: list[list[str]], timeout: float) -> list[dict]:
        limits.append(timeout)
        return [{"result": "survived", "report": None, "output": ""}]

    monkeypatch.setattr(mutant_check, "run_parts", record)
    mutant_check.run_check(repo, "sample")
    mutant_check.run_check(repo, "sample", full=True)

    assert limits == [120, 300]


def test_script_runs_from_the_command_line() -> None:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "check", "missing", "--old=a", "--new=b"],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 2
    assert "No module 'missing'" in result.stderr
