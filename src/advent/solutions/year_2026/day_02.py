"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
"""

from collections import defaultdict

from advent.core import Solver


class Day02(Solver):
    """Solution for day 2."""

    START = "r"
    WAYPOINTS = "roygbv"

    def prepare(self) -> None:
        """Precompute distances and ideal jump orders."""

        self.store.distances = defaultdict(int)
        for i, start in enumerate(self.WAYPOINTS):
            for j, end in enumerate(self.WAYPOINTS):
                distance = j - i if j > i else j + len(self.WAYPOINTS) - i
                self.store.distances[start, end] = distance

        self.store.furthest = {}
        for start in self.WAYPOINTS:
            distance_pairs = sorted(
                [(self.store.distances[start, end], end) for end in self.WAYPOINTS], reverse=True
            )
            self.store.furthest[start] = distance_pairs

    def part1(self) -> int:
        """Sum distances of instruction jumps using precomputed values."""
        return sum(
            self.store.distances[start, end]
            for start, end in self.utils.windows(self.START + self.input.strip())
        )

    def part2(self) -> int:
        """
        Instructions become available jumps and prefer furthest jump from
        current position.
        """
        available = {p: self.input.count(p) for p in self.WAYPOINTS if p in self.input}
        total_dist = 0

        curr = self.START
        while available:
            for dist, next in self.store.furthest[curr]:
                if next not in available:
                    continue
                total_dist += dist
                curr = next
                available[next] -= 1
                if available[next] == 0:
                    del available[next]
                break

        return total_dist
