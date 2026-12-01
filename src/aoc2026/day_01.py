import time
from collections import Counter
from math import prod
from pathlib import Path


def find_n_most_common_values(values, n: int) -> set[int]:
    value_counts = Counter(values)
    start = min((n, 0))
    stop = n if n > 0 else len(values)
    counts = value_counts.most_common()[start:stop]
    return {value for value, _ in counts}


def solve_part_one(input_data: Path) -> int:
    values = tuple(map(int, input_data.read_text().splitlines()))
    most_common_values = find_n_most_common_values(values, 3)
    return prod(most_common_values)


def solve_part_two(input_data: Path) -> int:
    values = tuple(map(int, input_data.read_text().splitlines()))
    least_common_values = find_n_most_common_values(values, -3)
    return prod(least_common_values)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_01.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_01.txt"))  # 2811: Too low
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
