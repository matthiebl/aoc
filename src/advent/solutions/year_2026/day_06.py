"""
--- Day 6: Obscured Airfield ---
https://adventofcode.com/2026/day/6
"""

from functools import cached_property

from advent.core import Solver
from advent.utils.graph import UniGraph


class Day06(Solver):
    """Solution for day 6."""

    LIGHTS = {
        1: (47 + 30j),
        2: (29 + 59j),
        3: (56 + 35j),
    }
    LIGHT_OF_INTEREST = 2026

    @cached_property
    def graph(self) -> UniGraph[int, complex]:
        adjacency_list = {}
        for line in self.input.lines():
            u, *vs = list(map(abs, line.nums()))
            adjacency_list[u] = vs
        return UniGraph.from_edges(adjacency_list, default=0)

    def part1(self) -> int:
        """
        Assuming input is a square, step in from the edge one ring at a time
        until the ring is the singular central node.
        """
        degree = {n: len(self.graph.edges[n]) for n in self.graph}
        unseen = set(self.graph.nodes)
        while len(unseen) > 1:
            ring = {n for n in unseen if degree[n] <= 3}
            unseen -= ring
            for u in ring:
                for v in self.graph.edges[u]:
                    degree[v] -= 1
        return unseen.pop()

    def part2(self) -> str:
        """Solve part 2."""
        size = len(self.graph) ** 0.5 // 1

        corners = [n for n in self.graph if len(self.graph.edges[n]) == 2]

        dist_a, _ = self.graph.dijkstras_simple(corners[0])
        dist_b: dict[int, int] = {}
        for corner in corners:
            if dist_a[corner] == size - 1:
                dist_b, _ = self.graph.dijkstras_simple(corner)
                break

        for n in self.graph:
            da, db = dist_a[n], dist_b[n]
            self.graph[n] = (da + db - size + 1) // 2 + ((da - db + size - 1) // 2) * 1j

        t1, t2, t3 = self.LIGHTS[1], self.LIGHTS[2], self.LIGHTS[3]

        # Shift
        diff = t1 - self.graph[1]
        for n in self.graph:
            self.graph[n] += diff

        # Rotate
        real = False
        for _ in range(4):
            for n in self.graph:
                diff = self.graph[n] - t1
                self.graph[n] = t1 + (int(diff.imag) - int(diff.real) * 1j)
            if self.graph[2].real == t2.real and self.graph[3].real == t3.real:
                real = True
                break
            elif self.graph[2].imag == t2.imag and self.graph[3].imag == t3.imag:
                break

        # Flip
        for n in self.graph:
            self.graph[n] = (
                self.graph[n].real + (t1 - (self.graph[n] - t1)).imag * 1j
                if real
                else self.graph[n].imag * 1j + (t1 - (self.graph[n] - t1)).real
            )

        pos = self.graph[self.LIGHT_OF_INTEREST]
        return f"{pos.real:.0f},{pos.imag:.0f}"
