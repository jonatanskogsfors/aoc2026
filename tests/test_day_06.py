import pytest

from aoc2026 import day_06
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_06_1.txt"


def test_parse_input():
    parsed_input = day_06.parse_input(TEST_INPUT_1)
    assert parsed_input
    assert isinstance(parsed_input, dict)
    assert all(isinstance(value, set) for value in parsed_input.values())


def test_find_all_connections():
    parsed_input = day_06.parse_input(TEST_INPUT_1)
    connected_lights = day_06.find_all_connections(parsed_input)
    assert connected_lights["4"] == {"9", "1"}
    assert connected_lights["6"] == {"9", "1", "5", "8"}
    assert connected_lights["8"] == {"3", "6", "7"}


def test_find_corners():
    manual = day_06.parse_input(TEST_INPUT_1)
    lights_diagram = day_06.find_all_connections(manual)
    corners = day_06.find_corners(lights_diagram)
    assert corners == {"4", "2", "3", "7"}


def test_map_distances():
    manual = day_06.parse_input(TEST_INPUT_1)
    lights_diagram = day_06.find_all_connections(manual)
    distances = day_06.map_distances("1", lights_diagram)
    assert distances["1"] == 0
    assert distances["6"] == 1
    assert distances["3"] == 1
    assert distances["9"] == 2
    assert distances["5"] == 2
    assert distances["7"] == 3


@pytest.mark.parametrize(
    "given_coordinates, expected_coordinates",
    (
        (
            {"1": (0, 0), "2": (1, 2), "3": (3, 4)},
            {"1": (0, 0), "2": (1, 2), "3": (3, 4)},
        ),
        (
            {"1": (1, 2), "2": (2, 2), "3": (3, 3)},
            {"1": (0, 0), "2": (1, 0), "3": (2, 1)},
        ),
    ),
)
def test_get_relative_coordinate(given_coordinates, expected_coordinates):
    relative_coordinates = day_06.get_relative_coordinates(given_coordinates)
    assert relative_coordinates == expected_coordinates


def test_solving_part_1_gives_expected_value():
    answer = day_06.solve_part_one(TEST_INPUT_1)
    expected_answer = "6"
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    known_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    answer = day_06.solve_part_two(TEST_INPUT_1, "7", known_coordinates)
    expected_answer = (12, 22)
    assert answer == expected_answer
