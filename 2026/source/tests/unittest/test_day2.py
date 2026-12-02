import pytest

from advent_of_code.day2 import FarmhandRobot

@pytest.mark.parametrize(
        "input, expected",
        [
            ("obbvb", 16),
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35)
        ]
)
def test_compute_distance_travelled(input: str, expected: int):

    result = FarmhandRobot().compute_distance_travelled(input=input)
    assert result == expected

@pytest.mark.parametrize(
        "input, expected",
        [
            ("rybryb", "rrbbyy"),
            ("vrvbvg", "rvvvbg"),
        ]
)
def test_rearrange_input(input: str, expected: str):

    result = FarmhandRobot()._rearrange_input(input=input, starting_colour="r")
    assert result == expected

@pytest.mark.parametrize(
        "input, expected",
        [
            ("rybryb", 32),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103)
        ]
)
def test_compute_max_distance_travelled(input: str, expected: int):

    result = FarmhandRobot().compute_max_distance_travelled(input=input)
    assert result == expected