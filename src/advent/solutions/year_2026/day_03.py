"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
"""

from collections import defaultdict

from advent.core import Solver


class Day03(Solver):
    """Solution for day 3."""

    def prepare(self) -> None:
        grid = self.input.grid()
        self.store.trees = grid.find_all("#")
        self.store.tree_set = set((t.x, t.y) for t in self.store.trees)

    def part1(self) -> int:
        """
        Check all pairs on the same horizontal and look for matching
        trees to make the bottom two corners.
        """
        # Pre-compute all trees by row to get exact search space.
        tree_rows = defaultdict(list)
        for t in self.store.trees:
            tree_rows[t.y].append(t.x)

        squares = 0

        for y1, row in tree_rows.items():
            for i, x1 in enumerate(row):
                for x2 in row[i + 1 :]:
                    y2 = y1 + x2 - x1
                    if (x1, y2) in self.store.tree_set and (x2, y2) in self.store.tree_set:
                        squares += 1

        return squares

    def part2(self) -> int:
        """
        Check all pairs of points and look for matching trees to make the
        lower two corners at an offset of (dy, dx) from the others.
        """
        squares = 0

        for t1 in self.store.trees:
            for t2 in self.store.trees:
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

                if t3 in self.store.tree_set and t4 in self.store.tree_set:
                    squares += 1

        return squares
