"""Graph utilities"""

from collections import defaultdict, deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from heapq import heappop, heappush
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from _typeshed import SupportsRichComparison


class Graph[T]:
    """Graph operations"""

    def __init__(self) -> None:
        self.nodes: set[T] = set()
        self.edges: dict[T, list[Graph.Edge]] = defaultdict(list[Graph.Edge[T]])

    def add_node(self, v: T) -> None:
        self.nodes.add(v)

    def add_edge(self, v: T, w: T, cost: float = 1) -> None:
        self.add_node(v)
        self.add_node(w)
        self.edges[v].append(Graph.Edge(v, w, cost))

    @dataclass
    class Edge[U]:
        origin: U
        to: U
        cost: float = 1

    @staticmethod
    def a_star[N](
        source: N,
        target: N,
        heuristic: Callable[[N], int],
        neighbours: Callable[[N], Iterator[tuple[N, int]]],
    ):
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


class GGraph(Graph):
    """Grid based Graph"""

    type Node = complex
    type EdgeDict = dict[Node, dict[Node, int]]

    ### Initialisers

    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.nodes: dict[GGraph.Node, str] = {}
        self.edges: GGraph.EdgeDict = {}

    @classmethod
    def from_lines(
        cls, lines: list[str], is_node: Callable[[str], bool] = lambda _: True
    ) -> "GGraph":
        graph = cls(len(lines[0]), len(lines))
        graph.nodes = {
            x + y * 1j: c for y, row in enumerate(lines) for x, c in enumerate(row) if is_node(c)
        }
        graph.edges = {
            n: {n + d: 1 for d in (1, -1, 1j, -1j) if n + d in graph.nodes} for n in graph.nodes
        }
        return graph

    ### General

    def add_node(self, node: Node, value: str) -> None:
        self.nodes[node] = value
        if node not in self.edges:
            self.edges[node] = {}

    def add_edge(self, u: Node, v: Node, weight: int = 1) -> None:
        if u not in self.edges:
            self.edges[u] = {}
        self.edges[u][v] = weight

    def find_all(self, value: str) -> Iterator[Node]:
        for node, v in self.nodes.items():
            if v == value:
                yield node

    def find(self, value: str) -> Node:
        return next(self.find_all(value))

    ### Pathfinding and Searches

    def bfs(self, source: Node, target: Node) -> int:
        visited: set[GGraph.Node] = set()
        queue = deque([(0, source)])
        while queue:
            cost, node = queue.popleft()
            if node == target:
                return cost
            if node in visited:
                continue
            visited.add(node)
            for adj, w in self.edges[node].items():
                if adj not in visited:
                    queue.append((cost + w, adj))
        raise RuntimeError(f"there is no path from {source} to {target}")

    def dijkstras(self, source: complex) -> tuple[dict[Node, int], dict[Node, Node]]:
        dist: dict[GGraph.Node, int] = {source: 0}
        prev: dict[GGraph.Node, GGraph.Node] = {}
        pq = PQ[int, complex]()
        pq.push(0, source)
        while pq:
            cost, node = pq.pop()
            if node in dist and cost > dist[node]:
                continue
            for adj, w in self.edges[node].items():
                tentative = cost + w
                if adj not in dist or tentative < dist[adj]:
                    dist[adj] = tentative
                    prev[adj] = node
                    pq.push(tentative, adj)
        return dist, prev

    def a_star(self, source: Node, target: Node, heuristic: Callable[[Node], int] = lambda _: 0):
        return Graph.a_star(source, target, heuristic, lambda n: self.edges[n].items())
        dist: dict[GGraph.Node, int] = {}
        dist[source] = 0
        visited: set[GGraph.Node] = set()
        pq = PQ[int, complex]()
        pq.push(0, source)
        while pq:
            _, node = pq.pop()
            if node == target:
                return dist[node]
            if node in visited:
                continue
            visited.add(node)
            for adj, w in self.edges[node].items():
                tentative = dist[node] + w
                if adj not in dist or tentative < dist[adj]:
                    dist[adj] = tentative
                    pq.push(tentative + heuristic(adj), adj)
        raise RuntimeError(f"there is no path from {source} to {target}")

    ### Transforms

    def as_grid(self) -> list[list[str]]:
        grid = [["#" for _ in range(self.width)] for _ in range(self.height)]
        for n in self:
            grid[int(n.imag)][int(n.real)] = self[n]
        return grid

    ### Inbuilts

    def __contains__(self, node: Node) -> bool:
        return node in self.nodes

    def __len__(self) -> int:
        return len(self.nodes)

    def __iter__(self):
        return iter(self.nodes)

    def __getitem__(self, node: Node):
        return self.nodes[node]

    def __setitem__(self, node: Node, value: str) -> None:
        self.add_node(node, value)

    def __repr__(self) -> str:
        return f"GGraph(V={len(self)}, E={sum(len(self.edges[n]) for n in self.edges)})"

    def __str__(self) -> str:
        return "\n".join(["".join(row) for row in self.as_grid()])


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
