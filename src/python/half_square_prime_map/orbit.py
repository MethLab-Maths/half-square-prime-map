from .prime_map import half_square_prime_map


def analyse_orbit(start: int, max_iterations: int = 1000) -> dict:
    """
    analyse an orbit and identify its transient and cycle.

    Returns:
        start: Starting prime.
        sequence: Distinct visited primes.
        transient: Values before the cycle.
        cycle: Repeating cycle.
        transient_length: Number of transient values.
        cycle_length: Number of cycle values.

    if no cycle is found within the limit, cycle is None.
    """

    if max_iterations < 1:
        raise ValueError("max_iterations must be positive")

    sequence = []
    seen = {}

    current = start

    for _ in range(max_iterations):
        if current in seen:
            cycle_start = seen[current]

            transient = sequence[:cycle_start]
            cycle = sequence[cycle_start:]

            return {
                "start": start,
                "sequence": sequence,
                "transient": transient,
                "cycle": cycle,
                "transient_length": len(transient),
                "cycle_length": len(cycle),
            }

        seen[current] = len(sequence)
        sequence.append(current)

        current = half_square_prime_map(current)

    return {
        "start": start,
        "sequence": sequence,
        "transient": None,
        "cycle": None,
        "transient_length": None,
        "cycle_length": None,
    }


def generate_orbit(start: int, max_iterations: int = 1000) -> list[int]:
    """
    generate distinct values visited before the first repetition.
    """

    return analyse_orbit(start, max_iterations)["sequence"]
