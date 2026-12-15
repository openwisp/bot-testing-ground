def add(a, b):
    return a + b


def average(values):
    """Return the arithmetic mean, or reject an empty sequence."""
    if not values:
        raise ValueError("average requires at least one value")
    return sum(values) / len(values)
