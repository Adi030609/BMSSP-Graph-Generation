from __future__ import annotations
import random
from typing import Dict, List, Tuple, Optional
import sys
Node = int
Weight = float
Edge = Tuple[Node, Node, Weight]
Graph = Dict[Node, List[Tuple[Node, Weight]]]

def generate_sparse_directed_graph(n: int, m: int, max_w: float = 100.0, seed: Optional[int] = None) -> Tuple[Graph, List[Edge]]:
    if seed is not None:
        random.seed(seed)
    graph: Graph = {i: [] for i in range(n)}
    edges: List[Edge] = []
    for i in range(1, n):
        u = random.randrange(0, i)
        w = random.uniform(1.0, max_w)
        graph[u].append((i, w))
        edges.append((u, i, w))
    remaining = max(0, m - (n - 1))
    for _ in range(remaining):
        u = random.randrange(n)
        v = random.randrange(n)
        w = random.uniform(1.0, max_w)
        graph[u].append((v, w))
        edges.append((u, v, w))
    return graph, edges

def main():
    print("Enter number of Nodes:")
    n = int(sys.stdin.readline())
    print("Enter number of Edges:")
    m = int(sys.stdin.readline())

    graph, edges = generate_sparse_directed_graph(n, m, seed=0)
    print(f"Number of nodes: {n}")
    for node in graph:
        print(f"Node {node}: outgoing_edges={graph[node]}")

if __name__ == "__main__":
    main()
