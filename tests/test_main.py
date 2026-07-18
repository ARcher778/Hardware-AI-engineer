"""Tests for the application entry point."""

import pytest

from hae.main import main


def test_main_reports_readiness(capsys: pytest.CaptureFixture[str]) -> None:
    """Startup reports the expected readiness message."""
    main()

    captured = capsys.readouterr()
    assert captured.out == "Hardware AI Engineer is ready.\n"
