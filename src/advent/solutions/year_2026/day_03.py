"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
"""

from collections import defaultdict
from functools import cached_property

from advent.core import Solver
from advent.utils.point import Point


class Day03(Solver):
    """Solution for day 3."""

    @cached_property
    def trees(self) -> list[Point]:
        grid = self.input.grid()
        return grid.find_all("#")

    @cached_property
    def tree_set(self) -> set[tuple[int, int]]:
        return set((t.x, t.y) for t in self.trees)

    def part1(self) -> int:
        """
        Check all pairs on the same horizontal and look for matching
        trees to make the bottom two corners.
        """
        # Pre-compute all trees by row to get exact search space.
        tree_rows = defaultdict(list)
        for t in self.trees:
            tree_rows[t.y].append(t.x)

        squares = 0

        for y1, row in tree_rows.items():
            for i, x1 in enumerate(row):
                for x2 in row[i + 1 :]:
                    y2 = y1 + x2 - x1
                    if (x1, y2) in self.tree_set and (x2, y2) in self.tree_set:
                        squares += 1

        return squares

    def part2(self) -> int:
        """
        Check all pairs of points and look for matching trees to make the
        lower two corners at an offset of (dy, dx) from the others.
        """
        squares = 0

        for t1 in self.trees:
            for t2 in self.trees:
                # Only ever look for the second tree above and strictly to the right.
                # This prevents finding the same square twice.
                if t1.y < t2.y:
                    break
                if t1.x > t2.x or t1.y <= t2.y:
                    continue

                dx = t2.x - t1.x
                dy = t1.y - t2.y
                t3 = (t1.x + dy, t1.y + dx)
                t4 = (t2.x + dy, t2.y + dx)

                if t3 in self.tree_set and t4 in self.tree_set:
                    squares += 1

        return squares
