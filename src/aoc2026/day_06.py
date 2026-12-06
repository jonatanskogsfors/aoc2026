import heapq
import math
import time
from collections import defaultdict
from pathlib import Path
from typing import Any


class LightNotFoundError(Exception):
    pass


def parse_input(input_path: Path):
    return {
        target: set(destination.split(","))
        for target, destination in [
            row.split("-") for row in input_path.read_text().strip().splitlines()
        ]
    }


def find_all_connections(manual):
    diagram = defaultdict(set)
    for source, destination in manual.items():
        diagram[source] |= destination
        for light in destination:
            diagram[light].add(source)
    return diagram


def find_corners(lights_diagram):
    corner_connections = 2
    return {
        light
        for light, connections in lights_diagram.items()
        if len(connections) == corner_connections
    }


def map_distances(start_light: str, lights_diagram: dict[str, set[str]]):
    distances = {start_light: 0}
    unvisited = [(0, start_light)]

    while unvisited:
        current_distance, current_light = heapq.heappop(unvisited)
        if current_distance > distances.get(current_light, math.inf):
            continue
        for connecting_light in lights_diagram[current_light]:
            distance = current_distance + 1
            if distance < distances.get(connecting_light, math.inf):
                distances[connecting_light] = distance
                heapq.heappush(unvisited, (distance, connecting_light))
    return distances


def get_relative_coordinates(
    given_coordinates: dict[str, tuple[int, int]], relative_to="1"
) -> dict[str, tuple[int, int]]:
    relative_coordinates = {}
    origin = given_coordinates[relative_to]
    for light, coordinate in given_coordinates.items():
        if light == relative_to:
            relative_coordinates[light] = (0, 0)
        else:
            y = coordinate[0] - origin[0]
            x = coordinate[1] - origin[1]
            relative_coordinates[light] = (y, x)
    return relative_coordinates


def solve_part_one(input_path: Path):
    manual = parse_input(input_path)
    lights_diagram = find_all_connections(manual)
    corners = find_corners(lights_diagram)
    corner_distances = [map_distances(corner, lights_diagram) for corner in corners]
    for light in lights_diagram:
        if len({corner[light] for corner in corner_distances}) == 1:
            return light
    return None


def is_y_switched(coordinates_a, coordinates_b):
    ay = [abs(coordinates_a[key][0]) for key in ("1", "2", "3")]
    by = [abs(coordinates_b[key][0]) for key in ("1", "2", "3")]

    ax = [abs(coordinates_a[key][1]) for key in ("1", "2", "3")]
    bx = [abs(coordinates_b[key][1]) for key in ("1", "2", "3")]

    return ax != bx and ay != by


def is_dimension_reversed(coordinates_a, coordinates_b, dimension: int):
    a = [coordinates_a[key][dimension] for key in ("1", "2", "3")]
    b = [coordinates_b[key][dimension] for key in ("1", "2", "3")]

    return a != b


def solve_part_two(
    input_path: Path, specific_light: str = "2026", known_coordinates: dict | None = None
):
    known_coordinates = known_coordinates or {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    manual = parse_input(input_path)
    lights_diagram = find_all_connections(manual)
    corners = find_corners(lights_diagram)
    corner_a = corners.pop()
    corner_a_distances = map_distances(corner_a, lights_diagram)
    corner_b = min(
        corners.pop(), corners.pop(), key=lambda corner: corner_a_distances[corner]
    )
    corner_b_distances = map_distances(corner_b, lights_diagram)

    corner_distances = {
        light: corner_a_distances[light] + corner_b_distances[light]
        for light in lights_diagram
    }

    ordered_distances = sorted(set(corner_distances.values()))
    grid = [
        sorted(
            (
                light
                for light, distance in corner_distances.items()
                if distance == column_distance
            ),
            key=lambda light: corner_a_distances[light],
        )
        for column_distance in ordered_distances
    ]

    grid = fix_grid_rotation(grid, known_coordinates)
    index_for_1 = coordinates_for_light("1", grid)
    coordinate_for_1 = known_coordinates["1"]
    offset_y = coordinate_for_1[0] - index_for_1[0]
    offset_x = coordinate_for_1[1] - index_for_1[1]

    index_for_target_light = coordinates_for_light(specific_light, grid)
    return (
        index_for_target_light[0] + offset_y,
        index_for_target_light[1] + offset_x,
    )


def fix_grid_rotation(
    grid: list[list[Any]], known_coordinates: dict[Any, Any] | dict[str, tuple[int, int]]
):
    zeroed_coordinates = {
        light: (n, m) for n, row in enumerate(grid) for m, light in enumerate(row)
    }

    relative_coordinates_zeroed = get_relative_coordinates(
        {
            key: value
            for key, value in zeroed_coordinates.items()
            if key in known_coordinates
        }
    )
    relative_coordinates_known = get_relative_coordinates(known_coordinates)

    switch_x_y = is_y_switched(relative_coordinates_zeroed, relative_coordinates_known)
    if switch_x_y:
        relative_coordinates_zeroed = {
            key: (value[1], value[0])
            for key, value in relative_coordinates_zeroed.items()
        }
        grid = list(map(list, zip(*grid, strict=True)))

    reverse_y = is_dimension_reversed(
        relative_coordinates_zeroed, relative_coordinates_known, 0
    )
    reverse_x = is_dimension_reversed(
        relative_coordinates_zeroed, relative_coordinates_known, 1
    )

    if reverse_y:
        grid = list(reversed(grid))

    if reverse_x:
        grid = [list(reversed(row)) for row in grid]

    return grid


def coordinates_for_light(target_light: str, grid: list[list[str]]) -> tuple[int, int]:
    for n, row in enumerate(grid):
        for m, light in enumerate(row):
            if light == target_light:
                return (n, m)
    raise LightNotFoundError()


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_06.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_06.txt"))  # 48, 32
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
