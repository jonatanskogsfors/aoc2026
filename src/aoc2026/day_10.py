import heapq
import math
import time
from pathlib import Path

from aoc2026.point2d import Point2D


def parse_input(input_path: Path):
    raw_mazes = input_path.read_text().split("\n\n")
    return tuple(tuple(maze.splitlines()) for maze in raw_mazes)


def get_start_positions(maze):
    return {
        Point2D(x, y)
        for y, row in enumerate(maze)
        for x, character in enumerate(row)
        if character == "@"
    }


def get_shortest_path(maze, start_point):
    distances = {start_point: 0}
    unvisited = [(0, hash(start_point), start_point)]

    while unvisited:
        current_distance, _, current_position = heapq.heappop(unvisited)
        if maze[current_position.y][current_position.x] == "S":
            return distances[current_position]
        if current_distance > distances.get(current_position, math.inf):
            continue

        neighbors = [
            position
            for delta in (Point2D(1, 0), Point2D(-1, 0), Point2D(0, 1), Point2D(0, -1))
            if (position := current_position + delta)
            if (0 <= position.y < len(maze))
            and (0 <= position.x < len(maze[0]))
            and maze[position.y][position.x] != "#"
        ]

        for neighbor in neighbors:
            distance = current_distance + 1
            if distance < distances.get(neighbor, math.inf):
                distances[neighbor] = distance
                heapq.heappush(unvisited, (distance, hash(neighbor), neighbor))
    return distances


def solve_part_one(input_path: Path):
    mazes = parse_input(input_path)
    return math.prod(
        sum(
            get_shortest_path(maze, start_point)
            for start_point in get_start_positions(maze)
        )
        for maze in mazes
    )


def solve_part_two(input_path: Path):
    pass


def main():
    t0 = time.perf_counter()
    result_1 = solve_part_one(Path("input/input_10.txt"))
    t1 = time.perf_counter()
    print(f"Part 1 {t1 - t0:>8.3f} s\t{result_1}")

    t2 = time.perf_counter()
    result_2 = solve_part_two(Path("input/input_10.txt"))
    t3 = time.perf_counter()
    print(f"Part 2 {t3 - t2:>8.3f} s\t{result_2}")
    print(f"Total  {t3 - t0:>8.3f} s")


if __name__ == "__main__":
    main()
