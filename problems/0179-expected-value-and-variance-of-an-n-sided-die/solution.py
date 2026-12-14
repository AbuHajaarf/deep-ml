def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    expected_value = (n + 1) / 2
    e_x2 = (n + 1) * (2 * n + 1) / 6
    variance = e_x2 - expected_value ** 2

    return expected_value, variance