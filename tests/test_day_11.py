import pytest

from aoc2026 import day_11
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_11_1.txt"
TEST_INPUT_2 = INPUT_DIR / "test_input_11_2.txt"


def test_parse_input():
    parsed_input = day_11.parse_input(TEST_INPUT_1)
    assert parsed_input
    assert isinstance(parsed_input, tuple)


@pytest.mark.parametrize(
    "given_acc, given_instruction, expected_acc",
    (
        (11, "acc = acc + -3", 8),
        (8, "acc = 93 - acc", 85),
        (90, "acc = acc + 10 if acc < 100", 100),
        (100, "acc = acc + 10 if acc < 100", 100),
        (101, "acc = acc + -10 if acc > 100", 91),
        (91, "acc = acc + -10 if acc > 100", 91),
        (-10, "acc = acc + 10 if acc < -5", 0),
        (0, "acc = acc + 10 if acc < -5", 0),
        (-5, "acc = acc + -10 if acc > -10", -15),
        (-15, "acc = acc + -10 if acc > -10", -15),
    ),
)
def test_instruction(given_acc, given_instruction, expected_acc):
    acc = day_11.run_instruction(given_instruction, given_acc)
    assert acc == expected_acc


@pytest.mark.parametrize(
    "given_desired_output_range, given_instruction, expected_input_ranges",
    (
        ((1000, 1000), "acc = 1500 - acc", {(500, 500)}),
        ((1000, 1000), "acc = acc + 100", {(900, 900)}),
        ((1000, 1000), "acc = -100 - acc", {(-1100, -1100)}),
        ((1000, 1000), "acc = acc + -100", {(1100, 1100)}),
        ((1000, 1000), "acc = 1500 - acc if acc > 2000", {(1000, 1000)}),
        ((1000, 1000), "acc = acc + 100 if acc < 1000", {(900, 900), (1000, 1000)}),
    ),
)
def test_input_for_desired_output(
    given_desired_output_range, given_instruction, expected_input_ranges
):
    input_ranges = day_11.inputs_for_desired_output(
        given_desired_output_range, given_instruction
    )
    assert input_ranges == expected_input_ranges


def test_solving_part_1_gives_expected_value():
    answer = day_11.solve_part_one(TEST_INPUT_1)
    expected_answer = 3545
    assert answer == expected_answer


@pytest.mark.parametrize(
    "given_input, expected_answer",
    (
        (TEST_INPUT_1, 40),
        (TEST_INPUT_2, 2**20),
    ),
)
def test_solving_part_2_gives_expected_value(given_input, expected_answer):
    answer = day_11.solve_part_two(given_input)
    assert answer == expected_answer
