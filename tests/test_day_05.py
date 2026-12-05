import pytest

from aoc2026 import day_05
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_05_1.txt"


def test_parse_input():
    parsed_input = day_05.parse_input(TEST_INPUT_1)
    assert parsed_input
    assert isinstance(parsed_input, set)
    assert all(isinstance(button, str) for button in parsed_input)


@pytest.mark.parametrize(
    "given_display, given_button, expected_display",
    (
        (0, "[3]", 3),
        (3, "[3]", 33),
        (0, "[*11]", 0),
        (123, "[*11]", 1353),
        (118, "[/7]", 16),
        (16, "[/7]", 2),
        (101, "[1->8]", 808),
        (0, "[0->8]", 8),
        (123, "[oct]", 173),
        (173, "[oct]", 255),
        (26, "[bksp]", 2),
        (2, "[bksp]", 0),
        (0, "[bksp]", 0),
        (4096, "[*2]", 8192),
        (8192, "[*2]", 8192),
    ),
)
def test_button(given_display, given_button, expected_display):
    new_display = day_05.press_button(given_button, given_display)
    assert new_display == expected_display


def test_solving_part_1_gives_expected_value():
    answer = day_05.solve_part_one(TEST_INPUT_1)
    expected_answer = 4268
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_05.solve_part_two(TEST_INPUT_1)
    expected_answer = 35332647
    assert answer == expected_answer
