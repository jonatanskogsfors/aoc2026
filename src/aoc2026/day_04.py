import itertools
import time
from pathlib import Path


def parse_input(input_path: Path):
    return tuple(input_path.read_text().splitlines())


def matches(instruction, barcode):
    return all(b in (a, "?") for a, b in zip(itertools.cycle(instruction), barcode))


class NoMatchingInstructionFoundError(Exception):
    pass


def shortest_instruction_naive(barcode):
    colors_in_barcode = set(barcode.replace("?", ""))
    if not colors_in_barcode:
        return "r"
    for n in range(len(colors_in_barcode), len(barcode) + 1):
        for product in itertools.product(colors_in_barcode, repeat=n):
            instruction = "".join(product)
            if matches(instruction, barcode):
                return instruction
    raise NoMatchingInstructionFoundError()


def shortest_instruction(barcode):
    for n in range(1, len(barcode) + 1):
        instruction = ""
        barcode_bins = [[] for _ in range(n)]
        for m, character in enumerate(barcode):
            barcode_bins[m % n].append(character)

        for barcode_bin in barcode_bins:
            characters_in_bin = set(barcode_bin) - {"?"}
            if not characters_in_bin:
                instruction += "r"
            elif len(characters_in_bin) == 1:
                instruction += characters_in_bin.pop()
            else:
                break

        if len(instruction) == n:
            return instruction
    raise NoMatchingInstructionFoundError()


def solve_part_one(input_path: Path):
    barcodes = parse_input(input_path)
    return sum(len(shortest_instruction(barcode)) for barcode in barcodes)


def solve_part_two(input_path: Path):
    barcodes = parse_input(input_path)
    barcode = "".join(barcodes)
    return len(shortest_instruction(barcode))


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_04.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_04.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
