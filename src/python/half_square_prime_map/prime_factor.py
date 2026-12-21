
def least_prime_factor(n: int) -> int:
    """
    return the least prime factor of an integer n > 1.

    uses trial division.
    """

    if n <= 1:
        raise ValueError("n must be greater than 1")

    if n % 2 == 0:
        return 2

    factor = 3

    while factor * factor <= n:
        if n % factor == 0:
            return factor

        factor += 2

    return n
