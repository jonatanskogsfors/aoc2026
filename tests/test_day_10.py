import pytest

from aoc2026 import day_10
from aoc2026.point2d import Point2D
from tests import INPUT_DIR

TEST_INPUT_1 = INPUT_DIR / "test_input_10_1.txt"


def test_parse_input():
    parsed_input = day_10.parse_input(TEST_INPUT_1)
    assert isinstance(parsed_input, tuple)
    assert len(parsed_input) == 3
    assert all(isinstance(item, tuple) for item in parsed_input)


@pytest.mark.parametrize(
    "given_maze_index, expected_start_positions",
    (
        (0, {Point2D(1, 1), Point2D(7, 1), Point2D(13, 1)}),
        (1, {Point2D(1, 1), Point2D(7, 1), Point2D(13, 1), Point2D(19, 1)}),
        (2, {Point2D(1, 1), Point2D(9, 1), Point2D(17, 1)}),
    ),
)
def test_find_start_positions(given_maze_index, expected_start_positions):
    mazes = day_10.parse_input(TEST_INPUT_1)
    given_maze = mazes[given_maze_index]
    start_positions = day_10.get_start_positions(given_maze)
    assert start_positions == expected_start_positions


def test_find_shortest_path():
    maze, *_ = day_10.parse_input(TEST_INPUT_1)
    for start_position, expected_shortest_path in (
        (Point2D(1, 1), 8),
        (Point2D(7, 1), 8),
        (Point2D(13, 1), 12),
    ):
        shortest_path = day_10.get_shortest_path(maze, start_position)
        assert shortest_path == expected_shortest_path


def test_solving_part_1_gives_expected_value():
    answer = day_10.solve_part_one(TEST_INPUT_1)
    expected_answer = 48384
    assert answer == expected_answer


def test_solving_part_2_gives_expected_value():
    answer = day_10.solve_part_two(TEST_INPUT_1)
    # expected_answer =
    # assert answer == expected_answer
