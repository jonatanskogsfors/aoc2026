import pytest

from aoc2026 import day_01
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_01_1.txt"


@pytest.mark.parametrize(
    "given_values, given_n, expected_most_common_values",
    (
        ((1, 1, 2), 1, {1}),
        ((2, 2, 2, 1, 1, 3), 2, {1, 2}),
        ((1, 1, 2), -1, {2}),
        ((2, 2, 2, 1, 1, 3), -2, {1, 3}),
    ),
)
def test_find_n_most_common_values(given_values, given_n, expected_most_common_values):
    # Given a list of numbers
    # When getting a given number of most common values
    most_common_values = day_01.find_n_most_common_values(given_values, given_n)

    # Then the expected numbers are returned
    assert most_common_values == expected_most_common_values


def test_solving_part_1_gives_expected_value():
    answer = day_01.solve_part_one(TEST_INPUT_1)
    expected_answer = 186276
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_01.solve_part_two(TEST_INPUT_1)
    expected_answer = 193050
    assert answer == expected_answer
