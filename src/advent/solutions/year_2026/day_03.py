"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
"""

import math

from advent.core import Solver


class Day03(Solver):
    """Solution for day 3."""

    def prepare(self) -> None:
        grid = self.input.grid()
        self.store.trees = grid.find_all("#")
        self.store.tree_set = set((t.x, t.y) for t in self.store.trees)

    def part1(self) -> int:
        """
        Loop through all pairs of points to check if they make
        the top left and bottom right of a square respectively.
        """
        squares = 0

        for i, t1 in enumerate(self.store.trees):
            for t2 in self.store.trees[i + 1 :]:
                if t1.x >= t2.x or t1.y >= t2.y or t2.x - t1.x != t2.y - t1.y:
                    continue
                if (t1.x, t2.y) in self.store.tree_set and (t2.x, t1.y) in self.store.tree_set:
                    squares += 1

        return squares

    def part2(self) -> int:
        """
        Check all pairs of points to check if they make the hypotenuse
        of a square. Using angle and distance to determine expected
        locations of other two points.
        """
        squares = set()

        for i, t1 in enumerate(self.store.trees):
            for t2 in self.store.trees[i + 1 :]:
                if t1.x > t2.x or t1.y > t2.y:
                    continue

                hyp_angle = t1.angle_to(t2)
                adj_distance = t1.distance(t2) / 2**0.5

                corners = [tuple(t1), tuple(t2)]

                is_square = True
                for angle in [hyp_angle + math.pi / 4, hyp_angle - math.pi / 4]:
                    if not is_square:
                        break

                    act_x = t1.x + adj_distance * math.cos(angle)
                    act_y = t1.y + adj_distance * math.sin(angle)
                    x, y = round(act_x), round(act_y)

                    is_square &= (
                        math.isclose(act_x, x, abs_tol=1e-9)
                        and math.isclose(act_y, y, abs_tol=1e-9)
                        and (x, y) in self.store.tree_set
                    )
                    corners.append((x, y))

                if is_square:
                    squares.add(tuple(sorted(corners)))

        return len(squares)
