from pickle import NONE
import re
import time
from collections import defaultdict
from pathlib import Path

from aoc2026.point2d import Point2D

UP = Point2D(0, -1)
DOWN = Point2D(0, 1)
LEFT = Point2D(-1, 0)
RIGHT = Point2D(1, 0)

CIRCUIT_MAP = {
    frozenset((UP, DOWN)): "|",
    frozenset((UP, LEFT)): "J",
    frozenset((UP, RIGHT)): "L",
    frozenset((LEFT, RIGHT)): "-",
    frozenset((LEFT, DOWN)): "7",
    frozenset((RIGHT, DOWN)): "F",
}


def parse_input(input_path: Path):
    mainboard = {}
    for y, line in enumerate(input_path.read_text().splitlines()):
        for x, character in enumerate(line):
            if character != ".":
                mainboard[Point2D(x, y)] = character
    return mainboard, Point2D(x + 1, y + 1)


def deduce_traces(mainboard, dimension: Point2D):
    for corner, corner_trace in [
        ((Point2D(0, 0)), "F"),
        ((Point2D(dimension.x - 1, 0)), "7"),
        ((Point2D(0, dimension.y - 1)), "L"),
        ((Point2D(dimension.x - 1, dimension.y - 1)), "J"),
    ]:
        if corner not in mainboard:
            mainboard[corner] = corner_trace

    change = True
    while change:
        change = False
        for y in range(dimension.y):
            for x in range(dimension.x):
                position = Point2D(x, y)
                left = "#" if position.x == 0 else mainboard.get(position + LEFT, ".")
                right = (
                    "#"
                    if position.x == dimension.x - 1
                    else mainboard.get(position + RIGHT, ".")
                )
                above = "#" if position.y == 0 else mainboard.get(position + UP, ".")
                below = (
                    "#"
                    if position.y == dimension.y - 1
                    else mainboard.get(position + DOWN, ".")
                )

                left_connects = left in "-LF"
                right_connects = right in "-7J"
                above_connects = above in "|7F"
                below_connects = below in "|JL"

                left_blocks = left in "#|7J"
                right_blocks = right in "#|LF"
                above_blocks = above in "#-LJ"
                below_blocks = below in "#-7F"

                if position not in mainboard and (
                    (left_connects and right_connects) or (above_blocks and below_blocks)
                ):
                    mainboard[position] = "-"
                    change = True

                if position not in mainboard and (
                    (above_connects and below_connects) or (left_blocks and right_blocks)
                ):
                    mainboard[position] = "|"
                    change = True

                if position not in mainboard and (
                    (above_blocks and left_blocks) or (right_connects and below_connects)
                ):
                    mainboard[position] = "F"
                    change = True
                elif position not in mainboard and (
                    (above_blocks and right_blocks) or (left_connects and below_connects)
                ):
                    mainboard[position] = "7"
                    change = True
                elif position not in mainboard and (
                    (below_blocks and left_blocks) or (right_connects and above_connects)
                ):
                    mainboard[position] = "L"
                    change = True
                elif position not in mainboard and (
                    (below_blocks and right_blocks) or (left_connects and above_connects)
                ):
                    mainboard[position] = "J"
                    change = True

    return mainboard


def print_mainboard(mainboard, dimension: Point2D):
    rows = []
    for y in range(dimension.y):
        line = [mainboard.get(Point2D(x, y), ".") for x in range(dimension.x)]
        rows.append("".join(line))
    print("\n".join(rows))


def get_build_time(mainboard) -> int:
    trace_cost = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return sum(
        (1 + point.y + point.x * 1000) * trace_cost.get(trace, 0)
        for point, trace in mainboard.items()
    )


def inside_board(point: Point2D, dimension: Point2D) -> bool:
    return 0 <= point.x < dimension.x and 0 <= point.y < dimension.y


def follow_circuit(circuit, position, previous_position) -> Point2D | None:
    match circuit:
        case "|":
            a = position + UP
            b = position + DOWN
        case "-":
            a = position + LEFT
            b = position + RIGHT
        case "J":
            a = position + UP
            b = position + LEFT
        case "L":
            a = position + UP
            b = position + RIGHT
        case "F":
            a = position + RIGHT
            b = position + DOWN
        case "7":
            a = position + LEFT
            b = position + DOWN
        case _:
            return None
    return a if previous_position == b else b


def fill_board(mainboard: dict, dimension: Point2D) -> dict:
    UP = Point2D(0, -1)
    DOWN = Point2D(0, 1)
    LEFT = Point2D(-1, 0)
    RIGHT = Point2D(1, 0)

    start = Point2D(0, 0)

    previous_position = Point2D(0, 1)
    current_position = start
    visited = []

    while current_position not in visited:
        previous_direction = previous_position - current_position
        if circuit := mainboard.get(current_position):
            next_position = follow_circuit(circuit, current_position, previous_position)
        else:
            potential_next_direction = set()
            for direction in (UP, DOWN, LEFT, RIGHT):
                neighbor = current_position + direction
                if (
                    neighbor == previous_position
                    or not inside_board(neighbor, dimension)
                    or has_loop(neighbor, current_position, mainboard)
                ):
                    continue
                circuit = mainboard.get(neighbor, ".")
                match direction:
                    case UP if circuit in "|7F.":
                        potential_next_direction.add(direction)
                    case DOWN if circuit in "|JL.":
                        potential_next_direction.add(direction)
                    case LEFT if circuit in "-FL.":
                        potential_next_direction.add(direction)
                    case RIGHT if circuit in "-7J.":
                        potential_next_direction.add(direction)

            potential_circuits = {
                CIRCUIT_MAP[frozenset((previous_direction, direction))]
                for direction in potential_next_direction
            }

        visited.append(current_position)
        previous_position = current_position
        current_position = next_position

    return mainboard


def has_loop(position: Point2D, previous_position: Point2D, mainboard: dict) -> bool:
    visited = set()
    while position not in visited:
        mainboard = mainboard.get(position, ".")
        if next_position := follow_circuit(mainboard, position, previous_position):
            visited.add(position)
            position = next_position
            previous_position = position
        else:
            return False
    return len(visited) != len([value for value in mainboard.values() if value != "#"])


def solve_part_one(input_path: Path):
    mainboard, dimension = parse_input(input_path)
    mainboard = deduce_traces(mainboard, dimension)
    return get_build_time(mainboard)


def solve_part_two(input_path: Path):
    mainboard, dimension = parse_input(input_path)
    mainboard = deduce_traces(mainboard, dimension)
    mainboard = fill_board(mainboard, dimension)

    return get_build_time(mainboard)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_09.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_09.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
