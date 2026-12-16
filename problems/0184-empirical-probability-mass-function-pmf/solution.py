def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """

    value = []
    for i in samples:
        if i not in value:
            value.append(i)

    probability = []
    for i in value:
        probability.append( (i, samples.count(i) / len(samples)))
    
    return probability
