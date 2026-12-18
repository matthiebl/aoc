"""
--- Day 9: Peaceful Parlor ---
https://adventofcode.com/2026/day/9
"""

from collections import defaultdict
from functools import cached_property

from advent.core import Solver
from advent.utils.grid import Grid
from advent.utils.point import Point


class Day09(Solver):
    """Solution for day 9."""

    possible_moves = {
        "|": [Point(0, -1), Point(0, 1)],
        "-": [Point(-1, 0), Point(1, 0)],
        "F": [Point(0, 1), Point(1, 0)],
        "7": [Point(0, 1), Point(-1, 0)],
        "L": [Point(1, 0), Point(0, -1)],
        "J": [Point(-1, 0), Point(0, -1)],
    }

    @cached_property
    def grid(self) -> Grid:
        return self.input.grid()

    def part1(self) -> int:
        """Solve part 1."""
        grid = self.grid

        changed = True
        while changed:
            changed = False
            for p, trace in grid:
                if trace != ".":
                    continue
                possible = self.possible_tiles(grid, p)
                if len(possible) == 1:
                    grid.set(p, next(iter(possible)))
                    changed = True

        return self.time_cost(grid)

    def part2(self) -> int:
        """Solve part 2."""
        grid = self.grid

        restrictions: dict[Point, set[str]] = defaultdict(set)

        changed = True
        while changed:
            changed = False
            for p, trace in grid:
                if trace != ".":
                    continue
                possible = self.possible_tiles(grid, p, restrictions)
                if len(possible) == 1:
                    grid.set(p, next(iter(possible)))
                    changed = True
                    continue
                if len(possible) == 2:
                    for attempt in possible:
                        if self.creates_loop(grid, p, attempt):
                            restrictions[p].add(attempt)
                            changed = True
                            continue

        return self.time_cost(grid)

    def creates_loop(self, grid: Grid[str], point: Point, trace: str) -> bool:
        a, b = [point + dp for dp in self.possible_moves[trace]]
        if grid.get(a) == ".":
            a, b = b, a
        last = point
        while grid.get(a) != ".":
            (next,) = set([a + dp for dp in self.possible_moves[grid.get(a)]]) - {last}  # type: ignore[index]
            a, last = next, a
        return a == b

    def possible_tiles(
        self, grid: Grid[str], point: Point, restrictions: dict[Point, set[str]] = {}
    ) -> set[str]:
        if grid.get(point) != ".":
            return {grid.get(point)}  # type: ignore[arg-type]

        potential = {
            (0, -1): {
                (None, "#", "-", "L", "J"): {"-", "F", "7"},
                ("|", "F", "7"): {"|", "L", "J"},
            },
            (0, 1): {
                (None, "#", "-", "F", "7"): {"-", "L", "J"},
                ("|", "L", "J"): {"|", "F", "7"},
            },
            (-1, 0): {
                (None, "#", "|", "J", "7"): {"|", "L", "F"},
                ("-", "L", "F"): {"-", "J", "7"},
            },
            (1, 0): {
                (None, "#", "|", "F", "L"): {"|", "7", "J"},
                ("-", "7", "J"): {"-", "F", "L"},
            },
        }

        possible = {"|", "-", "F", "7", "L", "J"}
        if point in restrictions:
            possible -= restrictions[point]

        for adj_p in point.neighbors4():
            adj_trace = grid.get(adj_p)
            dx, dy = adj_p.x - point.x, adj_p.y - point.y
            for k, v in potential[dx, dy].items():
                if adj_trace in k:
                    possible &= v

        return possible

    def time_cost(self, grid: Grid) -> int:
        tile_cost = {
            "#": 0,
            ".": 0,
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13,
        }
        return sum(tile_cost[trace] * (1 + p.y + 1000 * p.x) for p, trace in grid)
