"""
--- Day 12: Unfathomable Workshop ---
https://adventofcode.com/2026/day/12
"""

from collections.abc import Iterable
from functools import cached_property

from advent.core import Solver
from advent.utils.graph import GGraph


class Day12(Solver):
    """Solution for day 12."""

    @cached_property
    def recursive(self) -> dict[str, GGraph]:
        graphs: dict[str, GGraph] = {}
        for name, grid, _ in self.utils.chunks(self.input.sections(), n=3):
            graphs[name.strip()[6]] = GGraph.from_lines(grid.lines())
        return graphs

    @cached_property
    def mundane(self) -> dict[str, GGraph]:
        graphs: dict[str, GGraph] = {}
        for name, _, grid in self.utils.chunks(self.input.sections(), n=3):
            graphs[name.strip()[6]] = GGraph.from_lines(grid.lines(), lambda c: c == ".")
        return graphs

    @cached_property
    def door_positions(self) -> dict[complex, str]:
        size = self.mundane["T"].width
        return {
            size // 2: "U",
            size // 2 * 1j: "L",
            size // 2 + (size - 1) * 1j: "D",
            size - 1 + size // 2 * 1j: "R",
        }

    @cached_property
    def directions(self) -> dict[str, complex]:
        return {v: k for k, v in self.door_positions.items()}

    def part1(self) -> int:
        """Solve part 1."""
        costs: dict[int, dict[str, dict[str, dict[str, int]]]] = {0: {}}
        for name, g in self.mundane.items():
            costs[0][name] = {}
            for door, dir in self.door_positions.items():
                dist, _ = g.dijkstras_simple(door)
                costs[0][name][dir] = {
                    nd: dist[n] for n, nd in self.door_positions.items() if n != door and n in dist
                }

        # Intuition suggests each recursive maze should only
        # have an incoming path from the center of each edge.
        #
        # for name, g in self.recursive.items():
        #     print(name, [costs[0][g[1j * x]]["L"] for x in range(g.width)])

        for depth in range(1, 10):
            costs[depth] = {}
            for name, g in self.recursive.items():
                costs[depth][name] = {}

                def neighbours(
                    state: tuple[complex, str],
                ) -> Iterable[tuple[tuple[complex, str], int]]:
                    node, in_dir = state
                    for out_dir, weight in costs[depth - 1][g[node]][in_dir].items():
                        adj = node + GGraph.UDLR[out_dir]
                        if adj in g:
                            yield (adj, GGraph.UDLR_OPP[out_dir]), weight + 1
                        yield (node, out_dir), weight

                for door, dir in self.door_positions.items():
                    dist, _ = self.Graph[tuple[complex, str], None].dijkstras(
                        (door, dir), neighbours=neighbours
                    )
                    costs[depth][name][dir] = {
                        nd: dist[n, nd]
                        for n, nd in self.door_positions.items()
                        if (n, nd) != (door, dir) and (n, nd) in dist
                    }

        return costs[depth]["T"]["L"].get("R", 0)

    def part2(self) -> None:
        """Day 12 part 2 has no new puzzle."""
        return None
