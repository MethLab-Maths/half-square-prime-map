from half_square_prime_map.prime_factor import (
    get_factorisation_audit,
    reset_factorisation_audit,
    least_prime_factor,
)
from half_square_prime_map.prime_map import half_square_prime_map

import argparse
from collections import Counter
from math import isqrt
from time import perf_counter

from half_square_prime_map.orbit import analyse_orbit


def sieve_odd_primes(limit: int) -> list[int]:
    """generate all odd primes up to limit using the sieve of eratosthenes."""
    if limit < 3:
        return []

    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0:2] = b"\x00\x00"

    for p in range(2, isqrt(limit) + 1):
        if is_prime[p]:
            start = p * p
            count = (limit - start) // p + 1
            is_prime[start::p] = b"\x00" * count

    return [p for p in range(3, limit + 1, 2) if is_prime[p]]


def canonicalise_cycle(cycle: list[int]) -> tuple[int, ...]:
    """represent rotations of the same directed cycle identically."""
    rotations = [
        tuple(cycle[i:] + cycle[:i])
        for i in range(len(cycle))
    ]
    return min(rotations)


def search_orbits(limit: int, max_iterations: int = 1000) -> dict:
    if limit < 3:
        raise ValueError("limit must be at least 3")

    reset_factorisation_audit()
    least_prime_factor.cache_clear()
    half_square_prime_map.cache_clear()

    primes = sieve_odd_primes(limit)

    cycle_counts = Counter()
    transient_counts = Counter()
    cycle_examples = {}
    unresolved = []

    for p in primes:
        result = analyse_orbit(p, max_iterations=max_iterations)

        if result["cycle"] is None:
            unresolved.append(p)
            continue

        cycle_key = canonicalise_cycle(result["cycle"])
        cycle_counts[cycle_key] += 1
        transient_counts[result["transient_length"]] += 1
        cycle_examples.setdefault(cycle_key, []).append(p)

    return {
        "limit": limit,
        "prime_count": len(primes),
        "cycle_counts": dict(cycle_counts),
        "transient_counts": dict(transient_counts),
        "cycle_examples": cycle_examples,
        "unresolved_count": len(unresolved),
        "unresolved_examples": unresolved[:10],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--max-iterations", type=int, default=1000)
    args = parser.parse_args()

    start_time = perf_counter()
    results = search_orbits(args.limit, args.max_iterations)
    elapsed = perf_counter() - start_time

    print("HALF-SQUARE PRIME MAP EXPERIMENT")
    print("-" * 40)
    print(f"Limit: {results['limit']}")
    print(f"Odd primes examined: {results['prime_count']}")

    print("\nCycles:")
    for cycle, count in sorted(results["cycle_counts"].items()):
        print(f"{cycle}: {count} starting primes")

    print("\nTransient lengths:")
    for length, count in sorted(results["transient_counts"].items()):
        print(f"{length}: {count} starting primes")

    print(f"\nUnresolved orbits: {results['unresolved_count']}")

    if results["unresolved_examples"]:
        print(f"First unresolved starting primes: {results['unresolved_examples']}")

    print(f"\nRuntime: {elapsed:.3f} seconds")

    audit = get_factorisation_audit()

    print("\nFACTORISATION AUDIT")
    print("----------------------------------------")
    print(f"Factorisation inputs: {audit['factorisation_inputs']}")
    print(f"Largest input: {audit['largest_input']}")
    print(f"Inputs >= 2^64: {audit['inputs_at_or_above_2_64']}")
    print(f"Factorisations verified: {audit['factorisations_verified']}")
    print(
        "Primality checks >= 2^64: "
        f"{audit['primality_checks_at_or_above_2_64']}"
    )
