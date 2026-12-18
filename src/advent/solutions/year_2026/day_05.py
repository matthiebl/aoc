"""
--- Day 5: Rhythmic Factory ---
https://adventofcode.com/2026/day/5
"""

from collections import defaultdict, deque
from functools import cached_property

from advent.core import Solver


class Day05(Solver):
    """Solution for day 5."""

    @cached_property
    def buttons(self) -> list[str]:
        return [b[1:-1] for b in self.input.strip().split()]

    def part1(self) -> int:
        """Solve part 1."""
        return self.reachable_display_sum(limit=3)

    def part2(self) -> int:
        """Solve part 2."""
        return self.reachable_display_sum()

    def press_button(self, display: int, button: str) -> int:
        if button[0] == "*":
            return display * int(button[1:])
        if button[0] == "/":
            return display // int(button[1:])
        if button == "oct":
            return int(oct(display)[2:])
        if button == "bksp":
            return display // 10
        if button.isnumeric():
            return int(str(display) + button)
        left, right = button.split("->")
        return int(str(display).replace(left, right))

    def reachable_display_sum(self, limit: int = -1) -> int:
        """
        Key idea is that if we press a button and arrive at a value we could
        have reached with less presses, then every button from here on occupies
        duplicate search space of the previous path. Meaning we can stop early.

        This solution uses BFS to
        """
        possibilities: dict[int, int | float] = defaultdict(lambda: float("inf"))
        queue = deque([(0, 0)])

        while queue:
            depth, value = queue.popleft()
            if possibilities[value] <= depth:
                continue
            possibilities[value] = depth
            if depth == limit:
                continue

            for button in self.buttons:
                next = self.press_button(value, button)
                if next > 9999:
                    continue
                queue.append((depth + 1, next))

        return sum(possibilities)
