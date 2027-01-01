import subprocess
import sys

import pytest

from my_project.cli import main


def test_greets(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["Ada"]) == 0
    assert main(["--loud", "Ada"]) == 0
    assert capsys.readouterr().out == "Hello, Ada!\nHELLO, ADA!\n"


def test_explains_wrong_usage_on_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as stop:
        main([])
    assert stop.value.code == 2
    assert "usage: my-project" in capsys.readouterr().err


def test_runs_as_a_module() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "my_project", "--version"],
        capture_output=True,
        check=True,
        text=True,
    )
    assert result.stdout.startswith("my-project ")
