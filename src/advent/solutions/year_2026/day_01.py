"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""

from collections import Counter
from functools import cached_property

from advent.core import Solver


class Day01(Solver):
    """Solution for day 1."""

    @cached_property
    def most_common(self) -> list[tuple[int, int]]:
        nums = self.input.nums()
        counter = Counter(nums)
        return counter.most_common()

    def part1(self) -> int | float:
        """Solve part 1."""
        return self.utils.mul(n for n, _ in self.most_common[:3])

    def part2(self) -> int | float:
        """Solve part 2."""
        return self.utils.mul(n for n, _ in self.most_common[-3:])
