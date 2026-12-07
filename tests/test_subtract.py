"""Exercise the subtraction fixture used for review experiments."""

from ci_exp.file import subtract


def test_subtract():
    assert subtract(5, 3) == 2
