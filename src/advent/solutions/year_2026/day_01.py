"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""

from collections import Counter

from advent.core import Solver


class Day01(Solver):
    """Solution for day 1."""

    def prepare(self) -> None:
        nums = self.input.nums()
        counter = Counter(nums)
        self.store.common = counter.most_common()

    def part1(self) -> int | float:
        """Solve part 1."""
        return self.utils.mul(n for n, _ in self.store.common[:3])

    def part2(self) -> int | float:
        """Solve part 2."""
        return self.utils.mul(n for n, _ in self.store.common[-3:])
