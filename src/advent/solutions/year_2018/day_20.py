"""
--- Day 20: A Regular Map ---
https://adventofcode.com/2018/day/20
"""

from collections import defaultdict
from functools import cached_property

from advent.core import Solver
from advent.utils.graph import GGraph


class Day20(Solver):
    """Solution for day 20."""

    @cached_property
    def distances(self) -> list[int]:
        pos = []
        dists: dict[complex, int] = defaultdict(int)
        curr, prev = 0j, 0j
        for c in self.input[1:-1]:
            if c == "(":
                pos.append(curr)
            elif c == "|":
                curr = pos[-1]
            elif c == ")":
                curr = pos.pop()
            else:
                curr += GGraph.NSWE[c]
                if curr in dists:
                    dists[curr] = min(dists[curr], dists[prev] + 1)
                else:
                    dists[curr] = dists[prev] + 1
            prev = curr

        return list(dists.values())

    def part1(self) -> int:
        """Solve part 1."""
        return max(self.distances)

    def part2(self) -> int:
        """Solve part 2."""
        return sum(d >= 1000 for d in self.distances)
