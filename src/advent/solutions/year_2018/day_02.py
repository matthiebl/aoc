"""
--- Day 2: Inventory Management System ---
https://adventofcode.com/2018/day/2
"""

from collections import Counter
from functools import cached_property

from advent.core import Solver


class Day02(Solver):
    """Solution for day 2."""

    @cached_property
    def ids(self) -> list:
        return self.input.lines()

    def part1(self) -> int:
        """Solve part 1."""
        twos, threes = 0, 0
        for box_id in self.ids:
            counts = Counter(box_id).values()
            if 2 in counts:
                twos += 1
            if 3 in counts:
                threes += 1
        return twos * threes

    def part2(self) -> str:
        """Solve part 2."""
        for i, box_id in enumerate(self.ids):
            for compare in self.ids[i + 1 :]:
                if sum(a != b for a, b in zip(box_id, compare)) == 1:
                    return "".join(a for a, b in zip(box_id, compare) if a == b)
        return ""
