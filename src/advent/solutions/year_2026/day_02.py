"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
"""

from collections import defaultdict
from functools import cached_property

from advent.core import Solver


class Day02(Solver):
    """Solution for day 2."""

    START = "r"
    WAYPOINTS = "roygbv"

    @cached_property
    def maps(self) -> tuple[dict[tuple[str, str], int], dict[str, list[tuple[int, str]]]]:
        """Precompute distances and ideal jump orders."""

        distances: dict[tuple[str, str], int] = defaultdict(int)
        for i, start in enumerate(self.WAYPOINTS):
            for j, end in enumerate(self.WAYPOINTS):
                distance = j - i if j > i else j + len(self.WAYPOINTS) - i
                distances[start, end] = distance

        furthest: dict[str, list[tuple[int, str]]] = {}
        for start in self.WAYPOINTS:
            furthest[start] = sorted(
                [(distances[start, end], end) for end in self.WAYPOINTS],
                reverse=True,
            )

        return distances, furthest

    def part1(self) -> int:
        """Sum distances of instruction jumps using precomputed values."""
        distances, _ = self.maps
        return sum(
            distances[start, end]
            for start, end in self.utils.windows(self.START + self.input.strip())
        )

    def part2(self) -> int:
        """
        Instructions become available jumps and prefer furthest jump from
        current position.
        """
        _, furthest = self.maps
        available = {p: self.input.count(p) for p in self.WAYPOINTS if p in self.input}
        total_dist = 0

        curr = self.START
        while available:
            for dist, next in furthest[curr]:
                if next not in available:
                    continue
                total_dist += dist
                curr = next
                available[next] -= 1
                if available[next] == 0:
                    del available[next]
                break

        return total_dist
