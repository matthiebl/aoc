"""
--- Day 22: Mode Maze ---
https://adventofcode.com/2018/day/22
"""

from collections.abc import Iterator
from functools import cached_property

from advent.core import Solver
from advent.utils.graph import Graph


class Day22(Solver):
    """Solution for day 22."""

    ROCKY = 0
    WET = 1
    NARROW = 2

    TORCH = 0
    CLIMBING = 1
    NEITHER = 2

    ALLOWED_TOOLS = {
        ROCKY: (TORCH, CLIMBING),
        WET: (CLIMBING, NEITHER),
        NARROW: (TORCH, NEITHER),
    }

    @cached_property
    def data(self) -> list[int]:
        return self.input.nums()

    @cached_property
    def erosion(self) -> dict[tuple[int, int], int]:
        return {}

    @cached_property
    def risk(self) -> dict[tuple[int, int], int]:
        return {}

    def part1(self) -> int:
        """Solve part 1."""
        _, tx, ty = self.data
        return sum(self.risk_of(x, y) for x in range(tx + 1) for y in range(ty + 1))

    def part2(self) -> int:
        """Solve part 2."""
        _, tx, ty = self.data

        def heuristic(state: tuple[int, int, int]) -> int:
            x, y, _ = state
            return abs(tx - x) + abs(ty - y)

        def neighbours(state: tuple[int, int, int]) -> Iterator[tuple[tuple[int, int, int], int]]:
            x, y, tool = state

            for other_tool in self.ALLOWED_TOOLS[self.risk_of(x, y)]:
                if tool != other_tool:
                    yield (x, y, other_tool), 7

            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ax, ay = x + dx, y + dy
                if ax < 0 or ay < 0:
                    continue
                if tool in self.ALLOWED_TOOLS[self.risk_of(ax, ay)]:
                    yield (ax, ay, tool), 1

        return Graph.a_star((0, 0, self.TORCH), (tx, ty, self.TORCH), heuristic, neighbours)

    def risk_of(self, x: int, y: int) -> int:
        cached = self.risk.get((x, y))
        if cached is not None:
            return cached

        depth, tx, ty = self.data
        if (x, y) == (tx, ty):
            geo = 0
        elif x == 0:
            geo = y * 48271
        elif y == 0:
            geo = x * 16807
        else:
            self.risk_of(x - 1, y), self.risk_of(x, y - 1)
            geo = self.erosion[x - 1, y] * self.erosion[x, y - 1]

        self.erosion[x, y] = (geo + depth) % 20183
        self.risk[x, y] = self.erosion[x, y] % 3
        return self.risk[x, y]
