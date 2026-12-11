import pytest

from aoc2026 import day_08
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_08_1.txt"


def test_parse_input():
    parsed_input = day_08.parse_input(TEST_INPUT_1)
    assert len(parsed_input) == 3
    seed, start, length = parsed_input
    assert seed == "abcde"
    assert start == 60
    assert length == 8


@pytest.mark.parametrize(
    "given_state, given_step, expected_state",
    (
        ("abcde", 1, "abcdea"),
        ("abcdea", 2, "abcdeacb"),
        (
            "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd",
            11,
            "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
        ),
    ),
)
def test_apply_step(given_state, given_step, expected_state):
    new_state = day_08.apply_step(given_state, given_step)
    assert new_state == expected_state


def test_solving_part_1_gives_expected_value():
    answer = day_08.solve_part_one(TEST_INPUT_1)
    expected_answer = "dceacbed"
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_08.solve_part_two(TEST_INPUT_1)
    expected_answer = "edebcaac"
    assert answer == expected_answer
