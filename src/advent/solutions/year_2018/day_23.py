"""
--- Day 23: Experimental Emergency Teleportation ---
https://adventofcode.com/2018/day/23
"""

from functools import cached_property

import z3

from advent.core import Solver


class Day23(Solver):
    """Solution for day 23."""

    @cached_property
    def nanobots(self) -> list[tuple[int, ...]]:
        return list(self.utils.chunks(self.input.nums(), n=4))

    def part1(self) -> int:
        """Solve part 1."""
        lx, ly, lz, lr = max(self.nanobots, key=lambda n: n[3])
        return sum(
            self.utils.manhattan((lx, ly, lz), (x, y, z)) <= lr for x, y, z, _ in self.nanobots
        )

    def part2(self) -> int:
        """Solve part 2."""
        x, y, z = z3.Int("x"), z3.Int("y"), z3.Int("z")
        opt = z3.Optimize()
        projections = tuple(
            (sx * x + sy * y + sz * z, sx, sy, sz)
            for sx in (-1, 1)
            for sy in (-1, 1)
            for sz in (-1, 1)
        )

        for bx, by, bz, r in self.nanobots:
            # Manhattan distance is the maximum of these eight linear forms.
            # Reuse the coordinate expressions and compute bot offsets in Python.
            in_range = z3.And(
                *(
                    projection <= r + sx * bx + sy * by + sz * bz
                    for projection, sx, sy, sz in projections
                )
            )
            opt.add_soft(in_range)

        distance = z3.Abs(x) + z3.Abs(y) + z3.Abs(z)
        opt.minimize(distance)

        if opt.check() == z3.sat:
            model = opt.model()
            dist: int = model.eval(distance).as_long()
            return dist
        return 0
