"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""

from collections.abc import Iterator
from functools import cached_property

from advent.core import Solver
from advent.utils.graph import GGraph


class Day10(Solver):
    """Solution for day 10."""

    @cached_property
    def all_mazes(self) -> list[list[GGraph]]:
        graphs: list[list[GGraph]] = []
        for section in self.input.sections():
            lines = section.lines()[1:-1]
            width = len(lines[0])
            splits = [x for x in range(width) if all(line[x] == "#" for line in lines)]
            graphs.append(
                [
                    GGraph.from_lines(
                        [line[low + 1 : high] for line in lines], is_node=lambda v: v in "@.S"
                    )
                    for low, high in self.utils.windows(splits)
                ]
            )
        return graphs

    def part1(self) -> int:
        """Solve part 1."""
        return self.utils.mul(
            sum(maze.bfs_simple(maze.find("@"), maze.find("S")) for maze in mazes)
            for mazes in self.all_mazes
        )

    def part2(self) -> int:
        """Solve part 2."""
        score = 1
        for mazes in self.all_mazes:
            start = tuple(maze.find("@") for maze in mazes)
            end = tuple(maze.find("S") for maze in mazes)
            dists = [maze.dijkstras_simple(n)[0] for maze, n in zip(mazes, end)]

            def neighbours(state: tuple[complex, ...]) -> Iterator[tuple[tuple[complex, ...], int]]:
                for d in (1, -1, 1j, -1j):
                    yield tuple(p + d if p + d in maze else p for maze, p in zip(mazes, state)), 1

            score *= self.Graph.a_star(
                start,
                end,
                heuristic=lambda state: max(dist[n] for dist, n in zip(dists, state)),
                neighbours=neighbours,
            )

        return score
