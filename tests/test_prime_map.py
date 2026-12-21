import pytest

from half_square_prime_map.prime_factor import least_prime_factor
from half_square_prime_map.prime_map import half_square_prime_map
from half_square_prime_map.orbit import generate_orbit

def test_least_prime_factor():
    assert least_prime_factor(5) == 5
    assert least_prime_factor(13) == 13
    assert least_prime_factor(25) == 5
    assert least_prime_factor(85) == 5


def test_prime_map_examples():
    assert half_square_prime_map(3) == 5
    assert half_square_prime_map(5) == 13
    assert half_square_prime_map(7) == 5
    assert half_square_prime_map(11) == 61
    assert half_square_prime_map(13) == 5
    assert half_square_prime_map(17) == 5


def test_image_congruence():
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        assert half_square_prime_map(p) % 4 == 1


def test_no_fixed_points():
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        assert half_square_prime_map(p) != p


def test_orbit():
    assert generate_orbit(3) == [3, 5, 13]
    assert generate_orbit(7) == [7, 5, 13]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        half_square_prime_map(1)

    with pytest.raises(ValueError):
        half_square_prime_map(9)

    with pytest.raises(ValueError):
        least_prime_factor(1)


def test_cycle_analysis():
    from half_square_prime_map.orbit import analyse_orbit

    result = analyse_orbit(3)

    assert result["sequence"] == [3, 5, 13]
    assert result["transient"] == [3]
    assert result["cycle"] == [5, 13]
    assert result["transient_length"] == 1
    assert result["cycle_length"] == 2


def test_cycle_from_different_start():
    from half_square_prime_map.orbit import analyse_orbit

    result = analyse_orbit(5)

    assert result["transient"] == []
    assert result["cycle"] == [5, 13]
    assert result["transient_length"] == 0
    assert result["cycle_length"] == 2


def test_iteration_limit():
    from half_square_prime_map.orbit import analyse_orbit

    result = analyse_orbit(3, max_iterations=1)

    assert result["cycle"] is None
    assert result["transient"] is None

from half_square_prime_map.prime_factor import (
    least_prime_factor,
    least_prime_factor_trial,
)


def test_pollard_factorisation_matches_trial_division():
    numbers = [
        25,
        85,
        119,
        1009,
        1000003 * 1000033,
    ]

    for n in numbers:
        assert least_prime_factor(n) == least_prime_factor_trial(n)


def test_large_prime_factorisation():
    n = 1000000007 * 1000000009
    assert least_prime_factor(n) == 1000000007
