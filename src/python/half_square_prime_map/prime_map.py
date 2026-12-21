from functools import lru_cache
from .prime_factor import least_prime_factor

@lru_cache(maxsize=100_000)
def half_square_prime_map(p: int) -> int:
    """
    compute T(p) = lpf((p² + 1) / 2).

    the input must be an odd prime.
    """
    if p < 3 or p % 2 == 0:
        raise ValueError("p must be an odd prime")

    if least_prime_factor(p) != p:
        raise ValueError("p must be prime")

    value = (p * p + 1) // 2

    return least_prime_factor(value)
