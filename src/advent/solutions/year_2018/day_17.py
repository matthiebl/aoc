"""
--- Day 17: Reservoir Research ---
https://adventofcode.com/2018/day/17
"""

from functools import cache, cached_property
from sys import setrecursionlimit

from advent.core import Solver
from advent.utils.graph import GGraph

setrecursionlimit(99999)


class Day17(Solver):
    """Solution for day 17."""

    @cached_property
    def clay(self) -> set[complex]:
        clay = set()
        for line in self.input.lines():
            a, b, c = line.nums()
            ac = a * (1j if line[0] == "y" else 1)
            for i in range(b, c + 1):
                ic = i * (1j if line[0] == "x" else 1)
                clay.add(ac + ic)
        return clay

    @cached_property
    def water(self) -> set[complex]:
        return set()

    @cached_property
    def still_water(self) -> set[complex]:
        return set()

    @cached_property
    def min_y(self) -> float:
        return min(p.imag for p in self.clay)

    @cached_property
    def max_y(self) -> float:
        return max(p.imag for p in self.clay)

    def part1(self) -> int:
        """Solve part 1."""
        self.spill_water(500, "D")
        return sum(self.min_y <= p.imag <= self.max_y for p in self.water)

    def part2(self) -> int:
        """Solve part 2."""
        for p in self.water - self.still_water:
            c = p
            while (c := c + GGraph.UDLR["L"]) in self.water:
                pass
            if c not in self.clay:
                continue
            c = p
            while (c := c + GGraph.UDLR["R"]) in self.water:
                pass
            if c in self.clay:
                self.still_water.add(p)
        return len(self.still_water)

    @cache
    def spill_water(self, pos: complex, d: str) -> bool:
        if pos in self.clay:
            return True

        self.water.add(pos)

        if pos.imag >= self.max_y:
            return False

        blocked = self.spill_water(pos + GGraph.UDLR["D"], "D")
        if not blocked:
            return False
        # down is blocked

        if d == "D":
            blocked_l = self.spill_water(pos + GGraph.UDLR["L"], "L")
            blocked_r = self.spill_water(pos + GGraph.UDLR["R"], "R")
            if blocked_l and blocked_r:
                self.still_water.add(pos)
            return blocked_l and blocked_r

        blocked_c = self.spill_water(pos + GGraph.UDLR[d], d)
        return blocked_c
