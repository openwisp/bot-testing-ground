"""Verify the arithmetic mean for the review fixture."""

import pytest

from ci_exp.file import average


def test_average():
    assert average([1, 2]) == 1.5


def test_average_empty():
    with pytest.raises(ValueError, match="at least one"):
        average([])
