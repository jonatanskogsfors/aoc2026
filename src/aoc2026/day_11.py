import re
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

CONDITIONAL_PATTERN = re.compile(r"if acc (<|>) (-?\d+)")
ADDITION_PATTERN = re.compile(r"acc = acc \+ (-?\d+)")
SUBTRACTION_PATTERN = re.compile(r"acc = (-?\d+) - acc")


def parse_input(input_path: Path):
    return tuple(input_path.read_text().splitlines())


def split_range_on_conditional(input_range, output_range, instruction):
    new_ranges = set()
    if match := CONDITIONAL_PATTERN.search(instruction):
        comparator = match.group(1)
        limit = int(match.group(2))

        range_start, range_end = input_range
        match comparator:
            case ">" if range_start <= limit < range_end:
                new_ranges.add((limit + 1, range_end))
            case "<" if range_start < limit <= range_end:
                new_ranges.add((range_start, limit - 1))
            case ">" if range_start > limit:
                new_ranges.add((range_start, range_end))
            case "<" if range_end < limit:
                new_ranges.add((range_start, range_end))

        range_start, range_end = output_range
        match comparator:
            case ">" if range_start <= limit < range_end:
                new_ranges.add((range_start, limit))
            case "<" if range_start < limit <= range_end:
                new_ranges.add((limit, range_end))
            case ">" if range_end <= limit:
                new_ranges.add((range_start, range_end))
            case "<" if range_start >= limit:
                new_ranges.add((range_start, range_end))
    else:
        new_ranges.add(input_range)
    return new_ranges


def inputs_for_desired_output(output_range: tuple[int, int], instruction: str):
    reversed_function = reverse_instruction(instruction)

    new_start = reversed_function(output_range[0])
    new_end = reversed_function(output_range[1])
    if new_start > new_end:
        new_start, new_end = new_end, new_start

    return split_range_on_conditional((new_start, new_end), output_range, instruction)


def reverse_instruction(instruction: str) -> Callable[..., Any]:
    if match := ADDITION_PATTERN.match(instruction):
        operand = int(match.group(1))
        return lambda x: x - operand

    if match := SUBTRACTION_PATTERN.match(instruction):
        operand = int(match.group(1))
        return lambda x: operand - x

    return lambda x: x


def passes_conditional(acc, instruction):
    if match := CONDITIONAL_PATTERN.search(instruction):
        comparator = match.group(1)
        value = int(match.group(2))
        match comparator:
            case "<" if not acc < value:
                return False
            case ">" if not acc > value:
                return False
    return True


def run_instruction(instruction: str, acc: int):
    if not passes_conditional(acc, instruction):
        return acc

    if match := ADDITION_PATTERN.match(instruction):
        operand = int(match.group(1))
        acc = acc + operand
    elif match := SUBTRACTION_PATTERN.match(instruction):
        operand = int(match.group(1))
        acc = operand - acc

    return acc


def run_instructions(acc: int, instructions: tuple[str, ...]) -> int:
    for instruction in instructions:
        acc = run_instruction(instruction, acc)
    return acc


def merge_ranges(ranges):
    merged_ranges = []
    for range_start, range_end in sorted(ranges):
        if merged_ranges and range_start <= merged_ranges[-1][1] + 1:
            merged_ranges[-1] = (
                merged_ranges[-1][0],
                max(merged_ranges[-1][1], range_end),
            )
        else:
            merged_ranges.append((range_start, range_end))
    return merged_ranges


def solve_part_one(input_path: Path):
    instructions = parse_input(input_path)
    acc = 2026
    return run_instructions(acc, instructions)


def solve_part_two(input_path: Path):
    instructions = parse_input(input_path)
    solutions = [(2026, 2026)]
    for instruction in reversed(instructions):
        new_solutions = []
        for range_start, range_end in solutions:
            new_ranges = inputs_for_desired_output((range_start, range_end), instruction)
            new_solutions += list(new_ranges)
        solutions = merge_ranges(new_solutions)

    return sum(range_end - range_start + 1 for range_start, range_end in solutions)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_11.txt"))  # 23864804307976 (high)
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(
        Path("input/input_11.txt")
    )  # 922411132 (low), 170447164030314 (high), 170447164030400 (?)
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
