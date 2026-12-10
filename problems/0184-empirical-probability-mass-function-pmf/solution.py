def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    if not samples:
        return []

    n = len(samples)
    counts = {}

    for x in samples:
        counts[x] = counts.get(x, 0) + 1

    res = []
    for x in sorted(counts):
        res.append((x, counts[x] / n))

    return res
