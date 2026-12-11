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


@pytest.mark.parametrize(
    "given_seed_length, given_position, expected_source",
    (
        (5, 5, 0),
        (5, 6, 2),
        (5, 7, 1),
        (5, 8, 4),
        (5, 9, 3),
        (5, 10, 2),
        (5, 11, 6),
        (5, 12, 5),
        (5, 13, 4),
        (5, 14, 3),
        (5, 15, 8),
    ),
)
def test_step_for_position(given_seed_length, given_position, expected_source):
    source = day_08.source_for_position(given_seed_length, given_position)
    assert source == expected_source


@pytest.mark.parametrize(
    "given_seed, given_position, expected_character",
    (
        ("abcde", 5, "a"),
        ("abcde", 6, "c"),
        ("abcde", 7, "b"),
        ("abcde", 8, "e"),
        ("abcde", 9, "d"),
        ("abcde", 10, "c"),
        ("abcde", 11, "c"),
        ("abcde", 12, "a"),
        ("abcde", 13, "e"),
        ("abcde", 14, "d"),
        ("abcde", 15, "e"),
    ),
)
def test_character_for_position(given_seed, given_position, expected_character):
    character = day_08.character_for_position(given_seed, given_position)
    assert character == expected_character


def test_solving_part_1_gives_expected_value():
    answer = day_08.solve_part_one(TEST_INPUT_1)
    expected_answer = "dceacbed"
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_08.solve_part_two(TEST_INPUT_1)
    expected_answer = "edebcaac"
    assert answer == expected_answer
