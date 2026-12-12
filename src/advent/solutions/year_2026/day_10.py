"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""

from collections import defaultdict
from functools import cached_property
from heapq import heappop, heappush

from advent.core import Solver
from advent.utils.grid import Grid
from advent.utils.input_string import InputString
from advent.utils.point import Point


class Day10(Solver):
    """Solution for day 10."""

    @cached_property
    def data(self) -> list:
        return self.input.lines()

    def part1(self) -> int:
        """Solve part 1."""
        score = 1
        for maze_str in self.input.sections():
            score *= sum(map(self.min_moves, self.split_maze(maze_str)))
        return score

    def part2(self) -> int:
        """Solve part 2."""
        # 31, _, 38, 70, 537
        score = 1
        for maze_str in self.input.sections():
            mazes = self.split_maze(maze_str)
            helps = [self.dijkstras(maze) for maze in mazes]
            r = self.shortest_moves_sync(mazes, helps)
            print(r)
            score *= r
        return score

    def shortest_moves_sync(
        self, mazes: list[Grid], help: list[tuple[dict[Point, int | float], dict[Point, Point]]]
    ) -> int:
        shelters = tuple(maze.find("S") for maze in mazes)
        start = tuple(maze.find("@") for maze in mazes)

        seen = set()
        came_from = {}
        g_score = defaultdict(lambda: float("inf"))
        g_score[start] = 0

        f_score = defaultdict(lambda: float("inf"))
        f_score[start] = self.heuristic(start, mazes, help)
        queue = [(f_score[start], start)]

        while queue:
            cost, robots = heappop(queue)
            if robots == shelters:
                d = 0
                while robots in came_from:
                    robots = came_from[robots]
                    d += 1
                return d
            if robots in seen:
                continue
            seen.add(robots)

            for d in Point.CLOCK_4:
                adj = tuple(
                    p + d if maze.get(p + d) in (".", "@", "S") else p
                    for p, maze in zip(robots, mazes)
                )

                tentative = g_score[robots] + 1
                if tentative < g_score[adj]:
                    came_from[adj] = robots
                    g_score[adj] = tentative
                    f_score[adj] = tentative + self.heuristic(adj, mazes, help)
                    if (f_score[adj], adj) not in queue:
                        heappush(queue, (f_score[adj], adj))

    def heuristic(
        self,
        state: tuple[Point, ...],
        mazes: list[Grid],
        help: list[tuple[dict[Point, int | float], dict[Point, Point]]],
    ) -> tuple[int, Point]:
        res = []
        for pos, maze, (dist, prev) in zip(state, mazes, help):
            res.append(dist[pos])
        res = sorted(res)
        return res[-1]

    def min_moves(self, maze: Grid) -> int:
        dist, _ = self.dijkstras(maze)
        return dist[maze.find("@")]

    def dijkstras(self, maze: Grid) -> tuple[dict[Point, int | float], dict[Point, Point]]:
        robot, shelter = maze.find("@"), maze.find("S")
        paths = set(maze.find_all(".")) | {robot, shelter}

        queue: set[Point] = paths.copy()
        dist: dict[Point, int | float] = {p: float("inf") for p in paths}
        dist[shelter] = 0
        prev: dict[Point, Point] = {}
        while queue:
            pos = self.priority(queue, dist)
            queue.remove(pos)

            for adj in pos.neighbors4():
                if adj in paths:
                    alt = dist[pos] + 1
                    if alt < dist[adj]:
                        dist[adj] = alt
                        prev[adj] = pos

        return dist, prev

    def priority(self, available: set[Point], values: dict[Point, int | float]) -> Point:
        _, p = next(
            iter(sorted([(v, k) for k, v in values.items() if k in available], key=lambda t: t[0]))
        )
        return p

    def split_maze(self, maze_section: InputString) -> list[Grid]:
        lines = maze_section.lines()
        width, height = len(lines[0]), len(lines)
        splits = []
        for x in range(width):
            if all(lines[y][x] == "#" for y in range(height)):
                splits.append(x)
        subgrids = []
        for low, high in self.utils.windows(splits):
            string = "\n".join(line[low + 1 : high] for line in lines[1:-1])
            subgrids.append(InputString(string).grid())
        return subgrids
