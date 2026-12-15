"""Exercise review replacement with a controlled failing test."""


def progress_percentage(done, total):
    """Return the integer percentage of completed work."""
    return done * 100 // total


def test_empty_work_has_zero_progress():
    assert progress_percentage(0, 0) == 0
