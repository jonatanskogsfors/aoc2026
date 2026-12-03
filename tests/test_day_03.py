from pathlib import Path

import pytest

from aoc2026 import day_03
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_03_1.txt"
TEST_INPUT_2 = INPUT_DIR / "test_input_03_2.txt"
TEST_INPUT_3 = INPUT_DIR / "test_input_03_3.txt"
TEST_INPUT_4 = INPUT_DIR / "test_input_03_4.txt"
TEST_INPUT_5 = INPUT_DIR / "test_input_03_5.txt"
TEST_INPUT_6 = INPUT_DIR / "test_input_03_6.txt"
TEST_INPUT_7 = INPUT_DIR / "test_input_03_7.txt"
TEST_INPUT_8 = INPUT_DIR / "test_input_03_8.txt"
TEST_INPUT_9 = INPUT_DIR / "test_input_03_9.txt"
TEST_INPUT_10 = INPUT_DIR / "test_input_03_10.txt"


@pytest.mark.parametrize(
    "given_input_path, expected_forrest", ((TEST_INPUT_1, {0: {0, 4}, 4: {0, 4}}),)
)
def test_parse_input(given_input_path: Path, expected_forrest: dict[int, set[int]]):
    parsed_input = day_03.parse_input(given_input_path)
    assert parsed_input == expected_forrest


@pytest.mark.parametrize(
    "given_input_path, expected_answer",
    (
        (TEST_INPUT_1, 1),
        (TEST_INPUT_2, 1),
        (TEST_INPUT_3, 2),
        (TEST_INPUT_4, 2),
        (TEST_INPUT_5, 5),
        (TEST_INPUT_6, 30),
    ),
)
def test_solving_part_1_gives_expected_value(given_input_path, expected_answer):
    answer = day_03.solve_part_one(given_input_path)
    assert answer == expected_answer


@pytest.mark.parametrize(
    "given_input_path, expected_answer",
    (
        (TEST_INPUT_1, 1),
        (TEST_INPUT_7, 1),
        (TEST_INPUT_8, 1),
        (TEST_INPUT_9, 5),
        (TEST_INPUT_10, 196),
    ),
)
def test_solving_part_2_gives_expected_value(given_input_path, expected_answer):
    answer = day_03.solve_part_two(given_input_path)
    assert answer == expected_answer
