from collections import Counter
from half_square_prime_map.orbit import analyse_orbit
from half_square_prime_map.prime_factor import least_prime_factor


def is_prime(n: int) -> bool:
    return n >= 2 and least_prime_factor(n) == n

def search_orbits(limit: int) -> dict:
    """
    analyse the orbit of every odd prime <= limit.

    returns cycle and transient statistics.
    """

    if limit < 3:
        raise ValueError("limit must be at least 3")

    primes = [
        n for n in range(3, limit + 1, 2)
        if is_prime(n)
    ]

    cycle_counts = Counter()
    transient_counts = Counter()
    cycle_examples = {}

    for p in primes:
        result = analyse_orbit(p)

        if result["cycle"] is None:
            continue

        cycle_key = tuple(result["cycle"])

        cycle_counts[cycle_key] += 1
        transient_counts[result["transient_length"]] += 1

        cycle_examples.setdefault(cycle_key, []).append(p)

    return {
        "limit": limit,
        "prime_count": len(primes),
        "cycle_counts": dict(cycle_counts),
        "transient_counts": dict(transient_counts),
        "cycle_examples": cycle_examples,
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1000)
    args = parser.parse_args()

    results = search_orbits(args.limit)

    print("HALF SQUARE PRIME MAP EXPERIMENT")
    print("-" * 40)
    print(f"Limit: {results['limit']}")
    print(f"Odd primes examined: {results['prime_count']}")

    print("\nCycles:")
    for cycle, count in results["cycle_counts"].items():
        print(f"{cycle}: {count} starting primes")

    print("\nTransient lengths:")
    for length, count in sorted(results["transient_counts"].items()):
        print(f"{length}: {count} starting primes")
