"""Test the percentage helper used in progress messages."""

from ci_exp.file import percent


def test_percent():
    assert percent(1, 4) == 25
