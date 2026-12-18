"""Graph utilities"""

from collections import deque
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from heapq import heappop, heappush
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison


class Graph[N, V]:
    """Graph operations"""

    type NeighbourIterator = Callable[[N], Iterator[tuple[N, int]]]

    def __init__(self):
        self.nodes: dict[N, V] = {}
        self.edges: dict[N, dict[N, int]] = {}

    ### General

    def add_node(self, node: N, value: V) -> None:
        self.nodes[node] = value
        if node not in self.edges:
            self.edges[node] = {}

    def add_edge(self, u: N, v: N, weight: int = 1) -> None:
        if u not in self.edges:
            self.edges[u] = {}
        self.edges[u][v] = weight

    def find_all(self, value: V) -> Iterator[N]:
        for node, v in self.nodes.items():
            if v == value:
                yield node

    def find(self, value: V) -> N:
        return next(self.find_all(value))

    ### Pathfinding and Searches

    @staticmethod
    def bfs(source: N, target: N, neighbours: NeighbourIterator) -> int:
        visited: set[N] = set()
        queue = deque([(0, source)])
        while queue:
            cost, node = queue.popleft()
            if node == target:
                return cost
            if node in visited:
                continue
            visited.add(node)
            for adj, w in neighbours(node):
                if adj not in visited:
                    queue.append((cost + w, adj))
        raise RuntimeError(f"there is no path from {source} to {target}")

    @staticmethod
    def dijkstras(
        source: N,
        neighbours: NeighbourIterator,
    ) -> tuple[dict[N, int], dict[N, N]]:
        dist: dict[N, int] = {source: 0}
        prev: dict[N, N] = {}
        pq = PQ[int, N]()
        pq.push(0, source)
        while pq:
            cost, node = pq.pop()
            if node in dist and cost > dist[node]:
                continue
            for adj, w in neighbours(node):
                tentative = cost + w
                if adj not in dist or tentative < dist[adj]:
                    dist[adj] = tentative
                    prev[adj] = node
                    pq.push(tentative, adj)
        return dist, prev

    @staticmethod
    def a_star(
        source: N,
        target: N,
        heuristic: Callable[[N], int],
        neighbours: NeighbourIterator,
    ) -> int:
        dist: dict[N, int] = {source: 0}
        visited: set[N] = set()
        pq = PQ[int, complex]()
        pq.push(0, source)
        while pq:
            _, node = pq.pop()
            if node == target:
                return dist[node]
            if node in visited:
                continue
            visited.add(node)
            for adj, w in neighbours(node):
                tentative = dist[node] + w
                if adj not in dist or tentative < dist[adj]:
                    dist[adj] = tentative
                    pq.push(tentative + heuristic(adj), adj)
        raise RuntimeError(f"there is no path from {source} to {target}")

    ### Inbuilts

    def __contains__(self, node: N) -> bool:
        return node in self.nodes

    def __len__(self) -> int:
        return len(self.nodes)

    def __iter__(self):
        return iter(self.nodes)

    def __getitem__(self, node: N):
        return self.nodes[node]

    def __setitem__(self, node: N, value: V) -> None:
        self.add_node(node, value)

    def __repr__(self) -> str:
        return f"GGraph(V={len(self)}, E={sum(len(self.edges[n]) for n in self.edges)})"

    def __str__(self) -> str:
        return "\n".join(["".join(row) for row in self.as_grid()])


class UniGraph[N, V](Graph[N, V]):
    """Unidirected Graph"""

    ### Initialisers

    def __init__(self):
        super().__init__()

    @classmethod
    def from_edges(cls, edges: dict[N, Iterable[N]], default: V) -> "UniGraph":
        graph = cls()
        for u, adj in edges.items():
            graph.add_node(u, default)
            for v in adj:
                graph.add_node(v, default)
                graph.add_edge(u, v)
        return graph

    @classmethod
    def from_edges_w(cls, edges: dict[N, Iterable[tuple[N, int]]], default: V) -> "UniGraph":
        graph = cls()
        for u, adj in edges.items():
            graph.add_node(u, default)
            for v, w in adj:
                graph.add_node(v, default)
                graph.add_edge(u, v, weight=w)
        return graph

    ### General

    def add_edge(self, u: N, v: N, weight: int = 1) -> None:
        if u not in self.edges:
            self.edges[u] = {}
        self.edges[u][v] = weight
        if v not in self.edges:
            self.edges[v] = {}
        self.edges[v][u] = weight

    ### Pathfinding and Searches

    def bfs(self, source: N, target: N) -> int:
        return Graph.bfs(source, target, lambda n: self.edges[n].items())

    def dijkstras(self, source: N) -> tuple[dict[N, int], dict[N, N]]:
        return Graph.dijkstras(source, lambda n: self.edges[n].items())

    def a_star(
        self,
        source: N,
        target: N,
        heuristic: Callable[[N], int] = lambda _: 0,
    ):
        return Graph.a_star(source, target, heuristic, lambda n: self.edges[n].items())

    ### Transforms

    def as_grid(self) -> list[list[str]]:
        grid = [["#" for _ in range(self.width)] for _ in range(self.height)]
        for n in self:
            grid[int(n.imag)][int(n.real)] = self[n]
        return grid


class GGraph(Graph[complex, str]):
    """Grid based Graph"""

    type Node = complex

    DIR = (-1j, 1j, -1, 1)
    UDLR = {c: d for c, d in zip("UDLR", DIR)}
    UDLR_OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}

    ### Initialisers

    def __init__(self, width: int, height: int):
        super().__init__()
        self.width = width
        self.height = height

    @classmethod
    def from_lines(
        cls,
        lines: list[str],
        is_node: Callable[[str], bool] = lambda _: True,
    ) -> "GGraph":
        graph = cls(len(lines[0]), len(lines))
        graph.nodes = {
            x + y * 1j: c for y, row in enumerate(lines) for x, c in enumerate(row) if is_node(c)
        }
        graph.edges = {n: {n + d: 1 for d in cls.DIR if n + d in graph.nodes} for n in graph.nodes}
        return graph

    ### Pathfinding and Searches

    def bfs(self, source: Node, target: Node) -> int:
        return Graph.bfs(source, target, lambda n: self.edges[n].items())

    def dijkstras(self, source: Node) -> tuple[dict[Node, int], dict[Node, Node]]:
        return Graph.dijkstras(source, lambda n: self.edges[n].items())

    def a_star(
        self,
        source: Node,
        target: Node,
        heuristic: Callable[[Node], int] = lambda _: 0,
    ):
        return Graph.a_star(source, target, heuristic, lambda n: self.edges[n].items())

    ### Transforms

    def as_grid(self) -> list[list[str]]:
        grid = [["#" for _ in range(self.width)] for _ in range(self.height)]
        for n in self:
            grid[int(n.imag)][int(n.real)] = self[n]
        return grid


class PQ[C: SupportsRichComparison, T]:
    """Thin `heapq` wrapper so that item data is not compared."""

    def __init__(self):
        self.heap: list[PQ.Item] = []

    def push(self, cost: C, item: T) -> None:
        heappush(self.heap, PQ.Item(cost, item))

    def pop(self) -> tuple[C, T]:
        item: PQ.Item = heappop(self.heap)
        return item.cost, item.item

    def __len__(self):
        return len(self.heap)

    @dataclass(order=True)
    class Item:
        cost: C
        item: T = field(compare=False)
