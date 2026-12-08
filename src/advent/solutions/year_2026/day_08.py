"""
--- Day 8: Word Pass ---
https://adventofcode.com/2026/day/8
"""

from functools import cached_property

from advent.core import Solver


class Day08(Solver):
    """Solution for day 8."""

    START_OFFSET = 100000000000000

    @cached_property
    def data(self) -> list:
        return self.input.lines()

    def part1(self) -> str:
        """Solve part 1."""
        lines = self.data
        password = lines[0].split(": ")[-1]
        start, length = self.input.nums()
        i = 0
        while len(password) < start + length + 2:
            password = self.iter_password(password, i, i + 1)
            i += 1

        start -= 1
        return password[start : start + length]

    def part2(self) -> str:
        """Solve part 2."""
        lines = self.data
        password = lines[0].split(": ")[-1]
        start, length = self.input.nums()
        start += self.START_OFFSET
        i = 0
        target_length = 2 * ((start * 2) ** 0.5)
        while len(password) < target_length:
            password = self.iter_password(password, i, i + 1)
            i += 1

        pass_len = len(password)
        while pass_len < start:
            if pass_len + i + 1 > start:
                break
            pass_len += i + 1
            i += 1
        start -= 1
        potential_start = start - pass_len
        interesting_part = password[i : i + i + 1][::-1]
        return interesting_part[potential_start : potential_start + length]

    def iter_password(self, password: str, start: int, length: int) -> str:
        return password + password[start : start + length][::-1]
