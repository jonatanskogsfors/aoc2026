import pytest

from aoc2026 import day_02
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_02_1.txt"


@pytest.mark.parametrize(
    "given_input",
    (
        "obbvb",
        "roygbv",
        "vbgyor",
        "vvvvvv",
    ),
)
def test_parse_input(tmp_path, given_input):
    test_input = tmp_path / "input.txt"
    test_input.write_text(given_input)
    parsed_input = day_02.parse_input(test_input)
    assert parsed_input == given_input


@pytest.mark.parametrize(
    "given_color, expected_number",
    (
        ("r", 0),
        ("o", 1),
        ("y", 2),
        ("g", 3),
        ("b", 4),
        ("v", 5),
    ),
)
def test_color_to_number(given_color, expected_number):
    number = day_02.color_to_number(given_color)
    assert number == expected_number


@pytest.mark.parametrize(
    "given_number, expected_color",
    (
        (0, "r"),
        (1, "o"),
        (2, "y"),
        (3, "g"),
        (4, "b"),
        (5, "v"),
    ),
)
def test_number_to_color(given_number, expected_color):
    color = day_02.number_to_color(given_number)
    assert color == expected_color


@pytest.mark.parametrize(
    "given_position, given_color, expected_distance",
    (
        ("r", "o", 1),
        ("o", "b", 3),
        ("b", "b", 6),
        ("b", "v", 1),
        ("v", "b", 5),
    ),
)
def test_distance_to_next(given_position, given_color, expected_distance):
    distance = day_02.distance_to_next(given_position, given_color)
    assert distance == expected_distance


@pytest.mark.parametrize(
    "given_position, given_program, expected_next, expected_new_program",
    (
        ("r", "roygbv", "r", "oygbv"),
        ("r", "oygbv", "v", "oygb"),
        ("g", "roybv", "y", "robv"),
    ),
)
def test_furthest_remaining(
    given_position, given_program, expected_next, expected_new_program
):
    next_color, new_program = day_02.furthest_remaining(given_position, given_program)
    assert next_color == expected_next
    assert new_program == expected_new_program


@pytest.mark.parametrize(
    "given_input, expected_answer",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_solving_part_1_gives_expected_value(tmp_path, given_input, expected_answer):
    test_input = tmp_path / "input.txt"
    test_input.write_text(given_input)
    answer = day_02.solve_part_one(test_input)
    assert answer == expected_answer


@pytest.mark.parametrize(
    "given_input, expected_answer",
    (
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ),
)
def test_solving_part_2_gives_expected_value(tmp_path, given_input, expected_answer):
    test_input = tmp_path / "input.txt"
    test_input.write_text(given_input)
    answer = day_02.solve_part_two(test_input)
    assert answer == expected_answer
