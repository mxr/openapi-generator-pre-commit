from __future__ import annotations

from testing.try_repo import try_repo


def test_try_repo(tmp_path):
    proc = try_repo("openapi-generator", {"openapi.yaml": "openapi: 3.0.0\n"}, tmp_path)

    # with no subcommand the cli prints usage and exits 1, which proves the jar runs on the bundled JDK
    assert proc.returncode == 1, proc.stdout
    assert "usage: openapi-generator-cli <command>" in proc.stdout
