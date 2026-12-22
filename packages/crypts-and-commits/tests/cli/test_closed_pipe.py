import errno
import io
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest
from cac.cli.app import app
from cac.cli.common import PipeOutput, configure_output_encoding, handle_closed_pipes
from cac.core import lore, rumor
from typer.testing import CliRunner

LONG_BODY = "A line of stored text.\n" * 400


def _run_with_closed_pipe(root: Path, args: list[str], closed: set[str]) -> subprocess.CompletedProcess[bytes]:
    """Run the real CLI with the given streams connected to a pipe that nobody reads."""
    reader, writer = os.pipe()
    os.close(reader)
    try:
        return subprocess.run(
            [sys.executable, "-c", "from cac.cli.app import app; app()", *args],
            check=False,
            cwd=root,
            stdin=subprocess.DEVNULL,
            stdout=writer if "stdout" in closed else subprocess.PIPE,
            stderr=writer if "stderr" in closed else subprocess.PIPE,
            timeout=60,
        )
    finally:
        os.close(writer)


@pytest.mark.integration
@pytest.mark.parametrize(
    "args",
    [["lore", "get", "long"], ["--help"], ["boss", "--help"], ["lore", "get", "missing"]],
    ids=["long-get", "root-help", "module-help", "error-on-stdout"],
)
def test_closed_stdout_exits_1_quietly(tmp_path: Path, seed_world: Callable[[], None], args: list[str]) -> None:
    seed_world()
    lore.create_lore(tmp_path, "long", LONG_BODY, "Summary.")

    result = _run_with_closed_pipe(tmp_path, args, {"stdout"})

    assert (result.returncode, result.stderr) == (1, b"")


@pytest.mark.integration
def test_closed_stdout_does_not_undo_a_saved_record(tmp_path: Path, seed_world: Callable[[], None]) -> None:
    seed_world()

    result = _run_with_closed_pipe(
        tmp_path, ["lore", "create", "saved", "--summary", "Summary.", "--body", "Saved body."], {"stdout"}
    )

    assert (result.returncode, result.stderr) == (1, b"")
    assert lore.read_lore(tmp_path, "saved").body == "Saved body."


@pytest.mark.integration
@pytest.mark.parametrize("closed", [{"stderr"}, {"stdout", "stderr"}], ids=["stderr", "both"])
@pytest.mark.parametrize("args", [["bogus"], ["lore", "get"]], ids=["unknown-command", "missing-argument"])
def test_usage_error_on_closed_stderr_exits_1_quietly(tmp_path: Path, args: list[str], closed: set[str]) -> None:
    result = _run_with_closed_pipe(tmp_path, args, closed)

    assert result.returncode == 1
    assert not result.stdout


@pytest.mark.integration
def test_usage_error_still_shows_when_only_stdout_is_closed(tmp_path: Path) -> None:
    result = _run_with_closed_pipe(tmp_path, ["bogus"], {"stdout"})

    assert result.returncode == 2
    assert b"bogus" in result.stderr
    assert b"Traceback" not in result.stderr


class _FailingRaw(io.RawIOBase):
    def __init__(self, descriptor: int, code: int) -> None:
        self._descriptor = descriptor
        self._code = code

    def writable(self) -> bool:
        return True

    def fileno(self) -> int:
        return self._descriptor

    def write(self, data) -> int:
        raise OSError(self._code, os.strerror(self._code))


@pytest.mark.parametrize(
    ("platform", "code", "is_closed_pipe"),
    [
        ("win32", errno.EPIPE, True),
        ("win32", errno.EINVAL, True),
        ("win32", errno.ENOSPC, False),
        ("linux", errno.EPIPE, True),
        ("linux", errno.EINVAL, False),
        ("linux", errno.ENOSPC, False),
    ],
)
def test_only_a_closed_pipe_is_translated_and_redirected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, platform: str, code: int, is_closed_pipe: bool
) -> None:
    target = tmp_path / "target"
    with target.open("wb", buffering=0) as file:
        output = PipeOutput(io.TextIOWrapper(_FailingRaw(file.fileno(), code)))
        with monkeypatch.context() as patch:
            patch.setattr(sys, "platform", platform)
            with pytest.raises(OSError) as caught:
                output.write(b"lost")
        os.write(file.fileno(), b"later")

    assert isinstance(caught.value, BrokenPipeError) is is_closed_pipe
    assert caught.value.errno == (errno.EPIPE if is_closed_pipe else code)
    # A redirected descriptor swallows later writes; any other still reaches its target.
    assert target.read_bytes() == (b"" if is_closed_pipe else b"later")


@pytest.mark.parametrize("unbuffered", [False, True])
def test_open_pipe_is_wrapped_once_and_output_is_unchanged(monkeypatch: pytest.MonkeyPatch, unbuffered: bool) -> None:
    def write(wrap: bool) -> bytes:
        reader, writer = os.pipe()
        with open(reader, "rb") as source, open(writer, "wb", buffering=0) as raw:
            stream = io.TextIOWrapper(
                raw if unbuffered else io.BufferedWriter(raw),
                encoding="cp1252",
                errors="replace",
                write_through=unbuffered,
            )
            with monkeypatch.context() as patch:
                patch.setattr(sys, "stdout", stream)
                patch.setattr(sys, "stderr", io.StringIO())
                if wrap:
                    handle_closed_pipes()
                    wrapped = sys.stdout
                    assert wrapped is not stream
                    assert (wrapped.encoding, wrapped.errors) == (stream.encoding, stream.errors)
                    assert wrapped.write_through is unbuffered
                    handle_closed_pipes()
                    assert sys.stdout is wrapped
                configure_output_encoding()
                sys.stdout.write("first → line\nsecond\n")
                sys.stdout.flush()
            raw.close()
            return source.read()

    plain = write(wrap=False)
    assert "→".encode() in plain
    assert write(wrap=True) == plain


def test_streams_that_are_not_pipes_are_left_alone(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    with (tmp_path / "output.txt").open("w") as file:
        for stream in (file, io.StringIO(), io.TextIOWrapper(io.BytesIO())):
            with monkeypatch.context() as patch:
                patch.setattr(sys, "stdout", stream)
                patch.setattr(sys, "stderr", stream)
                handle_closed_pipes()
                assert sys.stdout is stream
                assert sys.stderr is stream


def test_invalid_argument_error_from_a_command_is_still_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, seed_world: Callable[[], None]
) -> None:
    seed_world()
    rumor.create_rumor(tmp_path, "r001-example", "Body.", "Summary.", "Test")

    def fail(*args, **kwargs):
        raise OSError(errno.EINVAL, "Invalid argument", "bad-name")

    monkeypatch.setattr(rumor, "get_payload", fail)
    result = CliRunner().invoke(app, ["rumor", "get", "r001-example"])

    assert result.exit_code == 1
    assert "Invalid argument" in result.output
    assert "bad-name" in result.output
