from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent


def test_try_repo(tmp_path):
    # pre-commit relpaths the repo against cwd, which fails across Windows drives
    with tempfile.TemporaryDirectory(dir=REPO_ROOT) as d:
        target = Path(d)
        (target / "openapi.yaml").write_text("openapi: 3.0.0\n")
        subprocess.check_call(("git", "init", "-q", str(target)))
        subprocess.check_call(("git", "-C", str(target), "add", "openapi.yaml"))

        proc = subprocess.run(
            (
                sys.executable,
                "-m",
                "pre_commit",
                "try-repo",
                str(REPO_ROOT),
                "openapi-generator",
                "--all-files",
            ),
            check=False,
            cwd=target,
            env={**os.environ, "PRE_COMMIT_HOME": str(tmp_path / "pre-commit-home")},
            capture_output=True,
            text=True,
        )
    output = proc.stdout + proc.stderr

    # with no subcommand the cli prints usage and exits 1, which proves the jar runs on the bundled JDK
    assert proc.returncode == 1, output
    assert "usage: openapi-generator-cli <command>" in output
