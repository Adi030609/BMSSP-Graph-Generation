# Synthetic Graph Dataset Generator

## Overview

This project provides a lightweight Python utility to **dynamically generate synthetic directed weighted graphs**.  
The generated graphs are intended for **comprehensive experimental analysis** of:

- **BMSSP (Bounded Multi-Source Shortest Path) algorithms**
- **Single-Source Shortest Path (SSSP) algorithms**, including but not limited to Dijkstra-based and Bellman–Ford-style methods

The generator produces **sparse directed graphs with positive edge weights**, suitable for controlled benchmarking and algorithmic evaluation.

---

## Key Features

- Dynamically generates graphs for arbitrary numbers of nodes and edges
- Ensures graph connectivity via a weak backbone
- Assigns random positive weights to edges
- Produces both:
  - An **adjacency-list graph representation**
  - A **flat edge list** for algorithmic experiments
- Deterministic output via optional random seed

---

## Graph Properties

- **Graph type:** Directed
- **Edge weights:** Positive real values
- **Sparsity:** Configurable via node (`n`) and edge (`m`) parameters
- **Connectivity:** Weakly connected backbone to avoid isolated nodes

---

## Use Case

This generator is designed to support:

- Empirical performance analysis of BMSSP algorithms
- Comparative studies between different SSSP algorithms
- Stress testing recursive, heap-based, and relaxation-heavy shortest path implementations
- Reproducible algorithm benchmarking using synthetic datasets

---

## Input Parameters

- `n` — Number of nodes
- `m` — Number of edges
- `max_w` — Maximum edge weight (default: `100.0`)
- `seed` — Random seed for reproducibility (optional)

---

## Output

- **Graph:** Dictionary-based adjacency list  
  `graph[u] = [(v1, w1), (v2, w2), ...]`
- **Edges:** List of `(source, destination, weight)` tuples

---

## Example Usage

```python
graph, edges = generate_sparse_directed_graph(n=1000, m=4000, seed=42)
