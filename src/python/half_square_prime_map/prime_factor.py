from functools import lru_cache
from math import gcd, isqrt

def least_prime_factor_trial(n: int) -> int:
    """reference implementation using trial division."""
    if n <= 1:
        raise ValueError("n must be greater than 1")

    if n % 2 == 0:
        return 2

    factor = 3
    while factor <= isqrt(n):
        if n % factor == 0:
            return factor
        factor += 2

    return n


def is_probable_prime(n: int) -> bool:
    """
    miller rabin primality test.

    deterministic for n < 2**64 using the selected bases.
    for larger integers, this is a strong probably prime test,
    not a mathematical primality proof.
    """
    if n < 2:
        return False

    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

    for p in small_primes:
        if n % p == 0:
            return n == p

    d = n - 1
    s = 0

    while d % 2 == 0:
        d //= 2
        s += 1

    if n < 2**64:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    else:
        bases = small_primes

    for a in bases:
        a %= n

        if a == 0:
            continue

        x = pow(a, d, n)

        if x == 1 or x == n - 1:
            continue

        for _ in range(s - 1):
            x = pow(x, 2, n)

            if x == n - 1:
                break
        else:
            return False

    return True

def pollard_rho(n: int) -> int:
    """find a nontrivial factor of a composite integer."""
    if n % 2 == 0:
        return 2

    if n % 3 == 0:
        return 3

    c = 1

    while True:
        x = 2
        y = 2
        divisor = 1

        while divisor == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n

            divisor = gcd(abs(x - y), n)

        if divisor != n:
            return divisor

        c += 1


def _factorise(n: int, factors: list[int]) -> None:
    """recursively collect prime factors."""
    if n == 1:
        return

    if is_probable_prime(n):
        factors.append(n)
        return

    divisor = pollard_rho(n)

    _factorise(divisor, factors)
    _factorise(n // divisor, factors)


@lru_cache(maxsize=100_000)
def least_prime_factor(n: int) -> int:
    """
    uses miller rabin pollard's Rho.
    for inputs >= 2**64 primality classification is
    probabilistic and must be independently certified
    before treating the result as a proven least prime factor.
    """
    if n <= 1:
        raise ValueError("n must be greater than 1")

    if n % 2 == 0:
        return 2

    factors = []
    _factorise(n, factors)

    return min(factors)
