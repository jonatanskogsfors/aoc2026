import time
from itertools import combinations
from pathlib import Path


def parse_input(input_path: Path):
    forrest = {}
    for n, row in enumerate(input_path.read_text().splitlines()):
        tree_row = set()
        for m, column in enumerate(row):
            if column == "#":
                tree_row.add(m)
        if tree_row:
            forrest[n] = tree_row
    return forrest


def locate_squares(forrest):
    squares = set()
    for row, trees in forrest.items():
        for a, b in combinations(trees, 2):
            other_row = row + abs(b - a)
            if {a, b} <= forrest.get(other_row, set()):
                squares.add(
                    tuple(sorted(((row, a), (row, b), (other_row, a), (other_row, b))))
                )
    return squares


def locate_twisted_squares(row_forrest: dict[int, set[int]]):
    wild_forrest = {(y, x) for y, trees in row_forrest.items() for x in trees}
    squares = set()
    for a, b in combinations(wild_forrest, 2):
        yd = b[0] - a[0]
        xd = b[1] - a[1]
        c = a[0] - xd, a[1] + yd
        d = b[0] - xd, b[1] + yd
        if {c, d} <= wild_forrest:
            squares.add(frozenset((a, b, c, d)))
    return squares


def solve_part_one(input_path: Path):
    forrest = parse_input(input_path)
    squares = locate_squares(forrest)
    return len(squares)


def solve_part_two(input_path: Path):
    forrest = parse_input(input_path)
    squares = locate_twisted_squares(forrest)
    return len(squares)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_03.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_03.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
