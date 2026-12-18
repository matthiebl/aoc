"""
--- Day 7: Lava Flows ---
https://adventofcode.com/2026/day/7
"""

from functools import cached_property

import z3

from advent.core import Solver

Symbols = dict[str, z3.Real]


class Day07(Solver):
    """Solution for day 7."""

    @cached_property
    def models(self) -> tuple[Symbols, z3.ModelRef, Symbols, z3.ModelRef]:
        """
        Making use of z3 here trivialises the major issues with part 2, where
        without it, we would need to resolve indirect instructions subsets as
        mini linear systems of their own. Implementing the resolution logic
        and solving the equalities is left as an exercise for the reader.
        """
        x_symbols, y_symbols = {}, {}
        x_solver, y_solver = z3.Solver(), z3.Solver()

        def get_x(name: str) -> z3.Symbol:
            if name not in x_symbols:
                x_symbols[name] = z3.Real(f"{name}_x")
            return x_symbols[name]

        def get_y(name: str) -> z3.Symbol:
            if name not in y_symbols:
                y_symbols[name] = z3.Real(f"{name}_y")
            return y_symbols[name]

        for line in self.input.lines():
            a, _, *rest = line.split()
            if rest[0] == "at":
                x, y = [int(n) for n in rest[1].split(",")]
                x_solver.add(get_x(a) == x)
                y_solver.add(get_y(a) == y)
            elif rest[0] == "between":
                _, b, _, c = rest
                x_solver.add(get_x(a) == (get_x(b) + get_x(c)) / 2)
                y_solver.add(get_y(a) == (get_y(b) + get_y(c)) / 2)
            else:
                xy, _, b = rest
                dx, dy = [int(n) for n in xy.split(",")]
                x_solver.add(get_x(a) == get_x(b) + dx)
                y_solver.add(get_y(a) == get_y(b) + dy)

        assert x_solver.check() == z3.sat and y_solver.check() == z3.sat

        return x_symbols, x_solver.model(), y_symbols, y_solver.model()

    def solution_of(self, name: str) -> str:
        x_symbols, x_model, y_symbols, y_model = self.models
        x = x_model[x_symbols[name]]
        y = y_model[y_symbols[name]]
        return f"{x},{y}"

    def part1(self) -> str:
        """Solve part 1."""
        return self.solution_of("SHOVEL")

    def part2(self) -> str:
        """Solve part 2."""
        return self.solution_of("X")
