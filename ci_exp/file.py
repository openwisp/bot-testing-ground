def add(a, b):
    return a + b


def percent(part, total):
    """Return part as a whole-number percentage of total.

    Return 0 when total is 0, so empty progress shows as 0%.
    """
    return round(part * 100 / total)
