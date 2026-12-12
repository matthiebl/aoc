"""Point and coordinate utilities."""

import math
from collections.abc import Iterator
from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class Point:
    """2D point with common operations."""

    x: int
    y: int

    # Direction constants (defined after class)
    NORTH: ClassVar["Point"]
    SOUTH: ClassVar["Point"]
    EAST: ClassVar["Point"]
    WEST: ClassVar["Point"]
    NORTH_EAST: ClassVar["Point"]
    SOUTH_EAST: ClassVar["Point"]
    SOUTH_WEST: ClassVar["Point"]
    NORTH_WEST: ClassVar["Point"]
    CLOCK_4: ClassVar[list["Point"]]
    CLOCK_8: ClassVar[list["Point"]]

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point") -> "Point":
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: int) -> "Point":
        return Point(self.x * scalar, self.y * scalar)

    def __lt__(self, other: "Point") -> bool:
        return True

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __iter__(self) -> Iterator[int]:
        yield self.x
        yield self.y

    @staticmethod
    def of(x: int, y: int) -> "Point":
        return Point(x, y)

    def distance(self, other: "Point") -> float:
        """Calculate Euclidean distance to another point."""
        distance: float = ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
        return distance

    def manhattan_distance(self, other: "Point") -> int:
        """Calculate Manhattan distance to another point."""
        return abs(self.x - other.x) + abs(self.y - other.y)

    def angle_to(self, other: "Point") -> float:
        """Calculate the angle in radians to another point."""
        return math.atan2(other.y - self.y, other.x - self.x)

    def neighbors4(self) -> Iterator["Point"]:
        """Yield 4 orthogonal neighbors (up, down, left, right)."""
        yield Point(self.x, self.y - 1)  # up
        yield Point(self.x + 1, self.y)  # right
        yield Point(self.x, self.y + 1)  # down
        yield Point(self.x - 1, self.y)  # left

    def neighbors8(self) -> Iterator["Point"]:
        """Yield 8 neighbors including diagonals."""
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                yield Point(self.x + dx, self.y + dy)

    @staticmethod
    def direction_from(string: str) -> "Point":
        letter_to_point = {
            "U": Point.NORTH,
            "R": Point.EAST,
            "D": Point.SOUTH,
            "L": Point.WEST,
        }
        if string in letter_to_point:
            return letter_to_point[string]

        dir_to_point = {
            "^": Point.NORTH,
            ">": Point.EAST,
            "v": Point.SOUTH,
            "<": Point.WEST,
        }
        if string in dir_to_point:
            return dir_to_point[string]

        raise ValueError(f"Direction {string} cannot be deduced")


# Define direction constants after the class is fully defined
Point.NORTH = Point(0, -1)
Point.SOUTH = Point(0, 1)
Point.EAST = Point(1, 0)
Point.WEST = Point(-1, 0)
Point.NORTH_EAST = Point(1, -1)
Point.SOUTH_EAST = Point(-1, 1)
Point.SOUTH_WEST = Point(-1, 1)
Point.NORTH_WEST = Point(1, -1)
Point.CLOCK_4 = [Point.NORTH, Point.EAST, Point.SOUTH, Point.WEST]
Point.CLOCK_8 = [
    Point.NORTH,
    Point.NORTH_EAST,
    Point.EAST,
    Point.SOUTH_EAST,
    Point.SOUTH,
    Point.SOUTH_WEST,
    Point.WEST,
    Point.NORTH_WEST,
]
