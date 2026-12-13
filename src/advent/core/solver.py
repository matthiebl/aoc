"""Base solver class for Advent of Code problems."""

from abc import ABC, abstractmethod
from pathlib import Path
from types import SimpleNamespace
from typing import Any

from advent.utils import Utils
from advent.utils.graph import Graph
from advent.utils.grid import Grid
from advent.utils.input_string import InputString
from advent.utils.point import Point


class Store:
    """Simple storage class for arbitrary attributes."""

    pass


class Solver(ABC):
    """Base class for all AoC solution implementations."""

    ALPHABET = "abcdefghijklmnopqrstuvwxyz"

    def __init__(self, year: int, day: int) -> None:
        self.year: int = year
        self.day: int = day
        self.utils = Utils
        self.input: InputString = InputString("")
        self.Grid = Grid
        self.Graph = Graph
        self.Point = Point
        self.store: SimpleNamespace = SimpleNamespace()

    def prepare(self) -> None:
        pass

    @abstractmethod
    def part1(self) -> Any:
        """Solve part 1 of the problem."""
        pass

    @abstractmethod
    def part2(self) -> Any:
        """Solve part 2 of the problem."""
        pass

    def solve(self) -> tuple[Any, Any]:
        """Solve both parts and return results."""
        self.prepare()
        return self.part1(), self.part2()

    @property
    def solution_dir(self) -> Path:
        return Path(f"src/advent/solutions/year_{self.year}")

    def load_input(self, input_path: str | None = None, literal: str | None = None) -> None:
        """
        Load input data.

        Uses the literal string if provided.
        Uses the default path to stored input if `None`.
        """
        if literal is not None:
            self.input = InputString(literal)
            return

        if input_path is None:
            path = Path(f"inputs/{self.year}/day_{self.day:02d}.txt")
        else:
            path = Path(input_path)

        if path.exists():
            data = path.read_text().strip()
            self.input = InputString(data)
        else:
            raise FileNotFoundError(f"Input file not found: {path}")
