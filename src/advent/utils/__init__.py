from collections import deque
from collections.abc import Generator, Iterable
from typing import overload


class Utils:
    @staticmethod
    @overload
    def mul(it: Iterable[int], start: int = 1) -> int: ...

    @staticmethod
    @overload
    def mul(it: Iterable[float], start: float = 1.0) -> float: ...

    @staticmethod
    def mul(it: Iterable[int | float], start: int | float = 1) -> int | float:
        """Similar to sum, returns the multiplication of all numbers in the iterable."""
        value = start
        for n in it:
            value *= n
        return value

    @staticmethod
    def chunks[T](it: Iterable[T], n: int = 2, exact: bool = True) -> Generator[tuple[T, ...]]:
        """A generator that returns chunks of size `n` from the iterable."""
        it = iter(it)
        try:
            tmp = []
            while True:
                for _ in range(n):
                    tmp.append(next(it))
                yield tuple(tmp)
                tmp = []
        except StopIteration:
            if tmp and not exact:
                yield tuple(tmp)

    @staticmethod
    def windows[T](it: Iterable[T], n: int = 2) -> Generator[tuple[T, ...]]:
        """A generator that returns the windows of size `n` from the iterable."""
        window: deque[T] = deque(maxlen=n)
        for i in it:
            window.append(i)
            if len(window) == n:
                yield tuple(window)

    @staticmethod
    def manhattan(a: Iterable[int], b: Iterable[int] | None = None) -> int:
        if b is None:
            from itertools import repeat

            b = repeat(0)

        return sum(abs(ai - bi) for ai, bi in zip(a, b))

    @staticmethod
    def euclidean_distance(
        a: Iterable[int], b: Iterable[int] | None = None, relative: bool = False
    ) -> float:
        """Returns the euclidean (direct point to point) distance of the two iterables `a` and `b`
        of arbitrary dimensions.

        If `b` is not provided, it is assumed to take the distance from the origin `(0, 0, ...)`.

        Args:
            a (Iterable[int]): Point A
            b (Iterable[int], optional): Point B. Defaults to origin (0, 0).
            relative (bool, optional): If actual distance not needed, skips sqrt operation.

        Returns:
            int: The distance between two points in space.
        """
        if b is None:
            from itertools import repeat

            b = repeat(0)

        summation = sum((n1 - n2) ** 2 for n1, n2 in zip(a, b))
        if relative:
            return summation
        from math import sqrt

        return sqrt(summation)
