import sys

import pytest

from src.cli.main import cli


MAX_LOG_TAIL_LINES = 1000


def test_logs_rejects_tail_above_documented_cap(monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        ["ao", "logs", "agent-123", "--tail", str(MAX_LOG_TAIL_LINES + 1)],
    )

    with pytest.raises(SystemExit) as exc_info:
        cli()

    assert exc_info.value.code == 2
    error = capsys.readouterr().err
    assert f"tail must be between 1 and {MAX_LOG_TAIL_LINES}" in error
