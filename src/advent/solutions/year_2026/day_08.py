"""
--- Day 8: Word Pass ---
https://adventofcode.com/2026/day/8
"""

from functools import cached_property
from math import floor

from advent.core import Solver


class Day08(Solver):
    """Solution for day 8."""

    START_OFFSET = 100000000000000

    @cached_property
    def password_location(self) -> tuple[int, int]:
        start, length = self.input.nums()
        return start - 1, length

    @cached_property
    def seed(self) -> str:
        return self.input.lines()[0].split()[-1]

    def get_character(self, index: int) -> str:
        if index < len(self.seed):
            return self.seed[index]

        index -= len(self.seed)

        # Find n, for which nth triangle number index falls after.
        # This is the quadratic formula resolution of the standard
        # triangle number formula on the following line.
        n = floor(((8 * index + 1) ** 0.5 - 1) / 2)
        # Find the triangle number m itself
        m = n * (n + 1) // 2
        # The character is index steps back (due to reverse order)
        # from the end of the range [n, n + n + m]
        return self.get_character(2 * n + m - index)

    def part1(self) -> str:
        """Solve part 1."""
        start, length = self.password_location
        return "".join(self.get_character(i) for i in range(start, start + length))

    def part2(self) -> str:
        """Solve part 2."""
        start, length = self.password_location
        start += self.START_OFFSET
        return "".join(self.get_character(i) for i in range(start, start + length))
