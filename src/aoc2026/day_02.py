import time
from pathlib import Path

from aoc2026.errors import AocError


def parse_input(input_path: Path) -> str:
    return input_path.read_text().strip()


def color_to_number(color: str) -> int:
    return "roygbv".index(color)


def number_to_color(number: int) -> str:
    return "roygbv"[number]


def distance_to_next(start_color: str, next_color: str) -> int:
    start_index = color_to_number(start_color)
    next_index = color_to_number(next_color)
    return next_index - start_index + 6 * (next_index <= start_index)


def furthest_remaining(position, program) -> tuple[str, str]:
    start_index = color_to_number(position)
    for n in reversed(range(1, 7)):
        best_index = (start_index + n) % 6
        color = number_to_color(best_index)
        if color in program:
            return color, program.replace(color, "", 1)
    raise AocError("Check your assumptions")


def solve_part_one(input_path: Path) -> int:
    program = parse_input(input_path)
    position = "r"
    distance = 0
    for next_color in program:
        distance += distance_to_next(position, next_color)
        position = next_color
    return distance


def solve_part_two(input_path: Path) -> int:
    program = parse_input(input_path)
    position = "r"
    distance = 0
    while program:
        next_color, program = furthest_remaining(position, program)
        distance += distance_to_next(position, next_color)
        position = next_color
    return distance


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_02.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_02.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
