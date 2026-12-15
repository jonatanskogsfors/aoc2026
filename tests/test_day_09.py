import pytest

from aoc2026 import day_09
from aoc2026.point2d import Point2D
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_09_1.txt"
TEST_INPUT_2 = INPUT_DIR / "test_input_09_2.txt"
TEST_INPUT_3 = INPUT_DIR / "test_input_09_3.txt"


def test_parse_input():
    parsed_input, dimension = day_09.parse_input(TEST_INPUT_1)
    assert parsed_input
    assert isinstance(parsed_input, dict)
    assert all(isinstance(key, Point2D) for key in parsed_input)
    assert dimension == Point2D(6, 6)


def test_deduce_puts_corners():
    given_mainboard = {}
    given_dimension = Point2D(6, 6)

    deduced_mainboard = day_09.deduce_traces(given_mainboard, given_dimension)

    expected_mainboard = {
        Point2D(0, 0): "F",
        Point2D(5, 0): "7",
        Point2D(0, 5): "L",
        Point2D(5, 5): "J",
    }
    assert deduced_mainboard == expected_mainboard


@pytest.mark.parametrize(
    "given_input, expected_answer",
    ((TEST_INPUT_1, 290521), (TEST_INPUT_2, 50104), (TEST_INPUT_3, 1853455)),
)
def test_solving_part_1_gives_expected_value(given_input, expected_answer):
    answer = day_09.solve_part_one(given_input)
    assert answer == expected_answer


@pytest.mark.parametrize(
    "given_input, expected_answer",
    ((TEST_INPUT_1, 662985), (TEST_INPUT_2, 50104), (TEST_INPUT_3, 2663193)),
)
def test_solving_part_2_gives_expected_value(given_input, expected_answer):
    answer = day_09.solve_part_two(given_input)
    assert answer == expected_answer
