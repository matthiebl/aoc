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
        self.build_risk_to(tx, ty)
        return sum(self.risk.values())

    def part2(self) -> int:
        """Solve part 2."""
        _, tx, ty = self.data
        self.build_risk_to(tx + ty // 2, ty + tx)

        def heuristic(state: tuple[int, int, str]) -> int:
            x, y, _ = state
            return abs(tx - x) + abs(ty - y)

        def neighbours(state: tuple[int, int, str]) -> Iterator[tuple[tuple[int, int, str], int]]:
            x, y, tool = state
            pos_risk = self.risk[x, y]
            if pos_risk == self.ROCKY:
                yield (x, y, "climbing"), 7
                yield (x, y, "torch"), 7
            elif pos_risk == self.WET:
                yield (x, y, "climbing"), 7
                yield (x, y, "neither"), 7
            elif pos_risk == self.NARROW:
                yield (x, y, "torch"), 7
                yield (x, y, "neither"), 7
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ax, ay = x + dx, y + dy
                if ax < 0 or ay < 0:
                    continue
                adj_risk = self.risk[ax, ay]
                if adj_risk == self.ROCKY:
                    if tool in ("climbing", "torch"):
                        yield (ax, ay, tool), 1
                elif adj_risk == self.WET:
                    if tool in ("climbing", "neither"):
                        yield (ax, ay, tool), 1
                elif adj_risk == self.NARROW:
                    if tool in ("torch", "neither"):
                        yield (ax, ay, tool), 1

        return Graph.a_star((0, 0, "torch"), (tx, ty, "torch"), heuristic, neighbours)

    def build_risk_to(self, tx: int, ty: int) -> None:
        depth, _, _ = self.data
        for x in range(tx + 1):
            for y in range(ty + 1):
                if (x, y) in self.risk:
                    continue
                if x == 0:
                    geo = y * 48271
                elif y == 0:
                    geo = x * 16807
                elif (x, y) == (tx, ty):
                    geo = 0
                else:
                    geo = self.erosion[x - 1, y] * self.erosion[x, y - 1]
                self.erosion[x, y] = (geo + depth) % 20183
                self.risk[x, y] = self.erosion[x, y] % 3
