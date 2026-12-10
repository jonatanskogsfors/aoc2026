import re
import time
from collections import defaultdict
from pathlib import Path

from aoc2026.point2d import Point2D

ABSOLUTE_PATTTERN = re.compile(r"(\w+) is at (\d+),(\d+)")
RELATIVE_PATTERN = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN_PATTERN = re.compile(r"(\w+) is between (\w+) and (\w+)")
BEYOND_PATTERN = re.compile(r"(\w+) is beyond (\w+) and (\w+)")
BEFORE_PATTERN = re.compile(r"(\w+) is before (\w+) and (\w+)")


class UnknownHintError(Exception):
    pass


class ThisIsGoingNowhereError(Exception):
    pass


def parse_input(input_path: Path):
    return input_path.read_text().splitlines()


def interpret_hint(hint) -> tuple:
    if match := ABSOLUTE_PATTTERN.match(hint):
        poi, x, y = match.groups()
        return ("absolute", poi, Point2D(int(x), int(y)))

    if match := RELATIVE_PATTERN.match(hint):
        poi, x, y, referenced_poi = match.groups()
        return ("relative", poi, Point2D(int(x), int(y)), referenced_poi)

    if match := BETWEEN_PATTERN.match(hint):
        poi, referenced_poi_a, referenced_poi_b = match.groups()
        return ("between", poi, referenced_poi_a, referenced_poi_b)

    if match := BEYOND_PATTERN.match(hint):
        poi, referenced_poi_a, referenced_poi_b = match.groups()
        return ("beyond", poi, referenced_poi_a, referenced_poi_b)

    if match := BEFORE_PATTERN.match(hint):
        poi, referenced_poi_a, referenced_poi_b = match.groups()
        return ("before", poi, referenced_poi_a, referenced_poi_b)

    raise UnknownHintError(hint)


def ponder_hint(hint, knowledge):
    new_knowledge = {}
    instruction = interpret_hint(hint)
    match instruction:
        case ("absolute", a, b):
            new_knowledge[a] = b
        case ("relative", a, delta, b):
            if b_position := knowledge.get(b):
                new_knowledge[a] = b_position + delta
        case ("between", a, b, c):
            if (b_position := knowledge.get(b)) and (c_position := knowledge.get(c)):
                new_knowledge[a] = b_position ^ c_position
        case ("beyond", a, b, c):
            if (b_position := knowledge.get(b)) and (c_position := knowledge.get(c)):
                new_knowledge[a] = c_position + (c_position - b_position)
        case ("before", a, b, c):
            if (b_position := knowledge.get(b)) and (c_position := knowledge.get(c)):
                new_knowledge[a] = b_position - (c_position - b_position)

    return knowledge | new_knowledge


def determine_required_knowledge(hint):
    instruction = interpret_hint(hint)
    match instruction:
        case ("absolute", _, _):
            return set()
        case ("relative", _, x):
            return {x}
        case ("between", _, x, y):
            return {x, y}


def locate_thing(thing: str, hints: list):
    knowledge = {}
    blocked_hints = defaultdict(set)
    hint_blocks = defaultdict(set)

    unblocked_hints = set()
    for hint in hints:
        instruction = interpret_hint(hint)
        if instruction[0] == "absolute":
            unblocked_hints.add(hint)
        elif instruction[0] == "relative":
            _, _, _, y = instruction
            blocked_hints[hint].add(y)
            hint_blocks[y].add(hint)
        elif instruction[0] == "between":
            _, x, y, z = instruction
            hint_blocks[y].add(hint)
            hint_blocks[z].add(hint)
            blocked_hints[hint].update((y, z))

            beyond_form = f"{z} is beyond {y} and {x}"
            hint_blocks[y].add(beyond_form)
            hint_blocks[x].add(beyond_form)
            blocked_hints[beyond_form].update((y, x))

            before_form = f"{y} is before {x} and {z}"
            hint_blocks[x].add(before_form)
            hint_blocks[z].add(before_form)
            blocked_hints[beyond_form].update((x, z))

    while unblocked_hints:
        hint = unblocked_hints.pop()
        new_knowledge = ponder_hint(hint, knowledge)
        if new_knowledge != knowledge:
            for known_thing in new_knowledge:
                for _blocked_hint in hint_blocks.pop(known_thing, []):
                    blocked_hints[_blocked_hint].discard(known_thing)
                    if not blocked_hints[_blocked_hint]:
                        unblocked_hints.add(_blocked_hint)
                        blocked_hints.pop(_blocked_hint)
        knowledge = new_knowledge
        if thing in knowledge:
            return knowledge.get(thing)

    raise ThisIsGoingNowhereError()


def solve_part_one(input_path: Path):
    hints = parse_input(input_path)
    shovel_position = locate_thing("SHOVEL", hints)
    return int(shovel_position.x), int(shovel_position.y)


def solve_part_two(input_path: Path):
    hints = parse_input(input_path)
    shovel_position = locate_thing("X", hints)
    return int(shovel_position.x), int(shovel_position.y)


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_07.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_07.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
