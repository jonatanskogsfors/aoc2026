import math
import re
import time
from pathlib import Path

SEED_PATTERN = re.compile(r"Seed: (\w+)")
START_PATTERN = re.compile(r"Password start: (\d+)")
LENGTH_PATTERN = re.compile(r"Password length: (\d+)")


def parse_input(input_path: Path):
    raw_input = input_path.read_text()

    seed = None
    if match := SEED_PATTERN.search(raw_input):
        seed = match.group(1)

    start = None
    if match := START_PATTERN.search(raw_input):
        start = int(match.group(1))

    length = None
    if match := LENGTH_PATTERN.search(raw_input):
        length = int(match.group(1))

    return seed, start, length


def apply_step(state, step):
    start = step - 1
    stop = start + step
    return state + state[start:stop][::-1]


def source_for_position(seed_length, position):
    group = int((math.sqrt(8 * (position - seed_length) + 1) - 1) / 2 + 1)
    group_start = (group - 1) * group // 2
    position_in_group = position - group_start - seed_length
    return group * 2 - 2 - position_in_group


def character_for_position(seed, position):
    seed_length = len(seed)
    source = seed_length + 1
    while source >= seed_length:
        source = source_for_position(seed_length, position)
        position = source
    return seed[source]


def solve_part_one(input_path: Path):
    seed, start, length = parse_input(input_path)
    step = 0
    while len(seed) < (start + length):
        step += 1
        seed = apply_step(seed, step)

    return seed[start - 1 : start + length - 1]


def solve_part_two(input_path: Path):
    seed, start, length = parse_input(input_path)
    start += 100_000_000_000_000
    password_characters = [
        character_for_position(seed, position - 1)
        for position in range(start, start + length)
    ]
    return "".join(password_characters)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_08.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_08.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
