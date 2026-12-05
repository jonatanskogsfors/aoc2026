import itertools
import re
import time
from pathlib import Path


class UnknownButtonError(Exception):
    pass


def parse_input(input_path: Path):
    raw_input = input_path.read_text()
    return set(re.findall(r"\[[\S]+]", raw_input))


def _button_splitter(button: str):
    button = button[1:-1]
    if button.isdigit():
        return [int(button)]
    if button[0] == "*":
        return ["*", int(button[1:])]
    if button[0] == "/":
        return ["/", int(button[1:])]
    if "->" in button:
        a, b = button.split("->")
        return [int(a), "->", int(b)]
    if button in ("oct", "bksp"):
        return [button]
    raise UnknownButtonError(button)


def press_button(button: str, display: int):
    new_value = display
    match _button_splitter(button):
        case ["*", a]:
            new_value *= a
        case ["/", a]:
            new_value //= a
        case [a, "->", b]:
            new_value = int(str(display).replace(str(a), str(b)))
        case ["oct"]:
            new_value = int(f"{display:0o}")
        case ["bksp"]:
            value = str(display)[:-1] or "0"
            new_value = int(value)
        case [a]:
            new_value = int(f"{display}{a}")

    display_size = 4
    if len(str(new_value)) > display_size:
        new_value = display
    return new_value


def solve_part_one(input_path: Path):
    buttons = parse_input(input_path)
    display_sum = set()
    for n in range(1, 4):
        for combination in itertools.product(tuple(buttons), repeat=n):
            display = 0
            for button in combination:
                display = press_button(button, display)
            display_sum.add(display)
    return sum(display_sum)


def solve_part_two(input_path: Path):
    buttons = parse_input(input_path)
    stack = []
    stack.extend((button, 0) for button in buttons)
    visited = set()

    while stack:
        button_display = stack.pop()
        if button_display not in visited:
            visited.add(button_display)
            new_display = press_button(*button_display)
            stack.extend(
                (next_button, new_display)
                for next_button in buttons
                if (next_button, new_display) not in visited
            )
    all_values = {display for _, display in visited}
    return sum(all_values)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_05.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_05.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
