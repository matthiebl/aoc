"""
--- Day 1: Chronal Calibration ---
https://adventofcode.com/2018/day/1
"""

from functools import cached_property

from advent.core import Solver


class Day01(Solver):
    """Solution for day 1."""

    @cached_property
    def frequencies(self) -> list[int]:
        return self.input.nums()

    def part1(self) -> int:
        """Solve part 1."""
        return sum(self.frequencies)

    def part2(self) -> int:
        """Solve part 2."""
        seen = set()
        freq = 0
        while True:
            for n in self.frequencies:
                freq += n
                if freq in seen:
                    return freq
                seen.add(freq)
