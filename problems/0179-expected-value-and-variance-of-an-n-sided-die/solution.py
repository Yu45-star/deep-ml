import numpy as np

def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    arr = np.arange(1, n + 1)
    expected_value = np.sum(arr) / n

    ex_sqr = arr ** 2
    variance = np.sum(ex_sqr) / n - expected_value ** 2

    return (expected_value, variance)