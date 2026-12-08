"""Exercise the percentage fixture used for review experiments."""

from ci_exp.file import percent


def test_percent():
    assert percent(1, 4) == 25
