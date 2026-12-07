"""Exercise the small arithmetic fixture used for review experiments."""

from ci_exp.file import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2
