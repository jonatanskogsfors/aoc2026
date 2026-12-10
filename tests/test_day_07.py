import pytest

from aoc2026 import day_07
from aoc2026.point2d import Point2D
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_07_1.txt"


def test_parse_input():
    parsed_input = day_07.parse_input(TEST_INPUT_1)
    assert parsed_input
    assert isinstance(parsed_input, list)
    assert all(isinstance(item, str) for item in parsed_input)


@pytest.mark.parametrize(
    "given_hint, expected_instruction",
    (
        ("A is at 10606,13707", ("absolute", "A", Point2D(10606, 13707))),
        ("B is +17,-161 from A", ("relative", "B", Point2D(17, -161), "A")),
        ("C is -91,+60 from D", ("relative", "C", Point2D(-91, 60), "D")),
        ("SHOVEL is between F and C", ("between", "SHOVEL", "F", "C")),
        ("C is beyond A and B", ("beyond", "C", "A", "B")),
        ("A is before B and C", ("before", "A", "B", "C")),
    ),
)
def test_interpret_hint(given_hint, expected_instruction):
    instruction = day_07.interpret_hint(given_hint)
    assert instruction == expected_instruction


@pytest.mark.parametrize(
    "given_knowledge, given_instruction, expected_new_knowledge",
    (
        ({}, "A is at 10606,13707", {"A": Point2D(10606, 13707)}),
        (
            {"A": Point2D(10606, 13707)},
            "B is +17,-161 from A",
            {"B": Point2D(10623, 13546)},
        ),
        (
            {"B": Point2D(10623, 13546), "E": Point2D(10379, 13888)},
            "D is between E and B",
            {"D": Point2D(10501, 13717)},
        ),
        ({}, "SHOVEL is between F and C", {}),
        (
            {"A": Point2D(10, 15), "B": Point2D(20, 20)},
            "C is beyond A and B",
            {"C": Point2D(30, 25)},
        ),
        (
            {"B": Point2D(20, 20), "C": Point2D(30, 25)},
            "A is before B and C",
            {"A": Point2D(10, 15)},
        ),
    ),
)
def test_ponder_hint(given_knowledge, given_instruction, expected_new_knowledge):
    knowledge = day_07.ponder_hint(given_instruction, given_knowledge)
    new_knowledge = {
        key: value for key, value in knowledge.items() if key not in given_knowledge
    }
    assert new_knowledge == expected_new_knowledge


def test_solving_part_1_gives_expected_value():
    answer = day_07.solve_part_one(TEST_INPUT_1)
    expected_answer = 10185, 13797
    assert answer == expected_answer
