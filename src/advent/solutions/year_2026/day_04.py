"""
--- Day 4: Perilous Pier ---
https://adventofcode.com/2026/day/4
"""

from functools import cached_property

from advent.core import Solver


class Day04(Solver):
    """Solution for day 4."""

    UNKNOWN = "?"

    @cached_property
    def barcodes(self) -> list[str]:
        return list(self.input.lines())

    def valid_sequence_length(self, barcode: str, length: int) -> bool:
        sequences = self.utils.chunks(barcode, length, exact=False)
        mask = [self.UNKNOWN] * length
        for sequence in sequences:
            for i, colour in enumerate(sequence):
                if colour == self.UNKNOWN:
                    continue
                if mask[i] != self.UNKNOWN and mask[i] != colour:
                    return False
                mask[i] = colour
        return True

    def shortest_sequence(self, barcode: str) -> int:
        for seq_len in range(1, len(barcode)):
            if self.valid_sequence_length(barcode, seq_len):
                return seq_len
        return len(barcode)

    def part1(self) -> int:
        """Solve part 1."""
        return sum(self.shortest_sequence(barcode) for barcode in self.barcodes)

    def part2(self) -> int:
        """Solve part 2."""
        barcode = "".join(self.barcodes)
        return self.shortest_sequence(barcode)
