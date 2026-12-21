
from functools import lru_cache
from math import prod

from sympy import factorint, isprime

FACTORISATION_AUDIT = {
    "factorisation_inputs": 0,
    "largest_input": 0,
    "inputs_at_or_above_2_64": 0,
    "factorisations_verified": 0,
    "primality_checks_at_or_above_2_64": 0,
}

def reset_factorisation_audit():
    for key in FACTORISATION_AUDIT:
        FACTORISATION_AUDIT[key] = 0


def get_factorisation_audit():
    return FACTORISATION_AUDIT.copy()


def least_prime_factor_trial(n: int) -> int:
    """reference implementation using trial division."""
    if n < 2:
        raise ValueError("n must be at least 2")

    if n % 2 == 0:
        return 2

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return divisor
        divisor += 2

    return n


@lru_cache(maxsize=100_000)
def least_prime_factor(n: int) -> int:
    """return the least prime factor after verifying factorisation."""
    if n < 2:
        raise ValueError("n must be at least 2")

    FACTORISATION_AUDIT["factorisation_inputs"] += 1
    FACTORISATION_AUDIT["largest_input"] = max(
        FACTORISATION_AUDIT["largest_input"], n
    )

    if n >= 2**64:
        FACTORISATION_AUDIT["inputs_at_or_above_2_64"] += 1

    factors = factorint(n)

    # Verify that the returned factors reconstruct the input.
    reconstructed = prod(
        prime**exponent
        for prime, exponent in factors.items()
    )

    if reconstructed != n:
        raise ArithmeticError(
            f"Factorisation verification failed for {n}"
        )

    # Check primality of every returned factor.
    for prime in factors:
        if prime >= 2**64:
            FACTORISATION_AUDIT[
                "primality_checks_at_or_above_2_64"
            ] += 1

        if not isprime(prime):
            raise ArithmeticError(
                f"Non-prime factor returned: {prime}"
            )

    FACTORISATION_AUDIT["factorisations_verified"] += 1

    return min(factors)
