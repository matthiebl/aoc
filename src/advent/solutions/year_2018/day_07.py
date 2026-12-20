"""
--- Day 7: The Sum of Its Parts ---
https://adventofcode.com/2018/day/7
"""

from collections import defaultdict
from functools import cached_property

from advent.core import Solver


class Day07(Solver):
    """Solution for day 7."""

    @cached_property
    def step_graph(self) -> tuple[set[str], dict[str, list[str]]]:
        steps = set()
        dependencies = defaultdict(list)
        for line in self.input.lines():
            [_, first, _, _, _, _, _, second, _, _] = line.split()
            steps |= {first, second}
            dependencies[second].append(first)
        return steps, dependencies

    def part1(self) -> str:
        """Solve part 1."""
        steps, dependencies = self.step_graph

        result: list[str] = []
        available = steps.copy()
        while available:
            for step in sorted(available):
                if step not in result and all(r in result for r in dependencies[step]):
                    break
            available.remove(step)
            result += step

        return "".join(result)

    def part2(self) -> int:
        """Solve part 2."""
        steps, dependencies = self.step_graph
        robots = 5

        result: set[str] = set()
        available = steps.copy()
        queue: list[tuple[int, str]] = []
        time = 0
        while available:
            next_step: str | None = None
            for step in sorted(available):
                if step not in result and all(r in result for r in dependencies[step]):
                    next_step = step
                    break
            if next_step is None or len(queue) == robots:
                queue.sort()
                time, step = queue.pop(0)
                result.add(step)
            elif len(queue) < robots:
                available.remove(next_step)
                queue.append((time + 61 + ord(next_step) - ord("A"), next_step))

        if queue:
            queue.sort()
            time = queue[-1][0]
        return time
