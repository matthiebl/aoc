"""
--- Day 11: Sprawling Warehouse ---
https://adventofcode.com/2026/day/11
"""

from functools import cached_property

from advent.core import Solver


class Day11(Solver):
    """Solution for day 11."""

    @cached_property
    def program(self) -> list[tuple[bool, int, str, int]]:
        instructions = []
        for line in self.input.lines():
            add = "+" in line
            [a, *bs] = line.nums()
            b = 0 if not bs else bs[0]
            cmp = "<" if "<" in line else ">" if ">" in line else ""
            instructions.append((add, a, cmp, b))
        return instructions

    def part1(self, acc: int = 2026) -> int:
        """Solve part 1."""
        for add, a, cmp, b in self.program:
            if cmp == "<" and acc >= b or cmp == ">" and acc <= b:
                continue
            if add:
                acc = acc + a
            else:
                acc = a - acc
        return acc

    def part2(self) -> int:
        """Solve part 2."""
        ranges = [(2026, 2026)]
        for add, a, cmp, b in self.program[::-1]:
            new_ranges = []
            if add:
                for lo, hi in ranges:
                    new_ranges.append((lo - a, hi - a))
            else:
                for lo, hi in ranges:
                    new_ranges.append((a - hi, a - lo))
            if cmp == "<":
                branch = []
                for lo, hi in new_ranges:
                    branch.append((lo, min(hi, b - 1)))
                for lo, hi in ranges:
                    branch.append((max(lo, b), hi))
                new_ranges = branch
            elif cmp == ">":
                branch = []
                for lo, hi in new_ranges:
                    branch.append((max(lo, b + 1), hi))
                for lo, hi in ranges:
                    branch.append((lo, min(hi, b)))
                new_ranges = branch
            ranges = []
            for lo, hi in sorted(new_ranges):
                if lo > hi:
                    continue
                if ranges and lo <= ranges[-1][1] + 1:
                    ranges[-1] = ranges[-1][0], max(ranges[-1][1], hi)
                else:
                    ranges.append((lo, hi))

        return sum(hi - lo + 1 for lo, hi in ranges)
