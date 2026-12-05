import pytest

from aoc2026 import day_04
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_04_1.txt"
TEST_INPUT_2 = INPUT_DIR / "test_input_04_2.txt"


def test_parse_input():
    parsed_input = day_04.parse_input(TEST_INPUT_1)
    assert isinstance(parsed_input, tuple)
    assert all(isinstance(item, str) for item in parsed_input)


@pytest.mark.parametrize(
    "given_instruction, given_barcode, expected_match",
    (
        ("r", "?", True),
        ("o", "??", True),
        ("yg", "?", True),
        ("bv", "???", True),
        ("rgb", "rgbrgbrgbr", True),
        ("vrv", "?rv", True),
        ("ovyvo", "o??v???y", True),
        ("bvbg", "??bg?v??", True),
        ("b", "??b?????", True),
        ("r", "o", False),
        ("oy", "?o", False),
        ("gbvrr", "gbvrg", False),
    ),
)
def test_instryction_match(given_instruction, given_barcode, expected_match):
    match = day_04.matches(given_instruction, given_barcode)
    assert match == expected_match


@pytest.mark.parametrize(
    "given_barcode, expected_shortest_instruction",
    (
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ),
)
def test_shortest_instruction(given_barcode, expected_shortest_instruction):
    instruction = day_04.shortest_instruction(given_barcode)
    assert len(instruction) == expected_shortest_instruction


def test_solving_part_1_gives_expected_value():
    answer = day_04.solve_part_one(TEST_INPUT_1)
    expected_answer = 16
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_04.solve_part_two(TEST_INPUT_2)
    expected_answer = 16
    assert answer == expected_answer
