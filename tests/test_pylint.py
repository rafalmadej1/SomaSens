"""Static code analysis tests using pylint."""

from pathlib import Path
import subprocess
import sys

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.lint
def test_pylint_static_analysis():
    """Run pylint static analysis across backend and tests."""
    command = [
        sys.executable,
        "-m",
        "pylint",
        f"--rcfile={REPO_ROOT / '.pylintrc'}",
        "backend",
        "tests",
    ]
    result = subprocess.run(
        command,
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if "No module named pylint" in result.stderr:
        pytest.fail(
            "pylint is not installed in the active Python environment. "
            "Install dependencies with: pip install -r requirements.txt"
        )
    assert result.returncode == 0, (
        f"pylint reported issues (exit code {result.returncode}):\n"
        f"{result.stdout}\n{result.stderr}"
    )
