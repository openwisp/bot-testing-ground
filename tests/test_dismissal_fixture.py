"""Exercise review replacement with a controlled failing test."""

import pytest


def progress_percentage(done, total):
    """Return the integer percentage of completed work."""
    if total < 0:
        raise ValueError("total cannot be negative")
    if total == 0:
        return 0
    return done * 100 // total


def test_empty_work_has_zero_progress():
    assert progress_percentage(0, 0) == 0


def test_negative_total_is_rejected():
    with pytest.raises(ValueError):
        progress_percentage(1, -1)
