# Complexity Cheatsheet

## Time Complexity

| Complexity | Name | Example |
|-----------|------|---------|
| O(1) | Constant | Hash map lookup, array index |
| O(log n) | Logarithmic | Binary search, balanced BST |
| O(n) | Linear | Single loop, hash table build |
| O(n log n) | Linearithmic | Merge sort, heap sort, sorting |
| O(n²) | Quadratic | Nested loops, brute force pairs |
| O(2ⁿ) | Exponential | Subsets, recursive fibonacci |
| O(n!) | Factorial | Permutations |

## Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable? |
|-----------|------|---------|-------|-------|---------|
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Tim Sort (Python) | O(n) | O(n log n) | O(n log n) | O(n) | Yes |
| Counting Sort | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes |
| Bucket Sort | O(n) | O(n) | O(n²) | O(n) | Yes |

## Data Structure Operations

| Structure | Access | Search | Insert | Delete | Space |
|-----------|--------|--------|--------|--------|-------|
| Array | O(1) | O(n) | O(n) | O(n) | O(n) |
| Linked List | O(n) | O(n) | O(1)* | O(1)* | O(n) |
| Hash Table | N/A | O(1)† | O(1)† | O(1)† | O(n) |
| BST (balanced) | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| Heap | N/A | O(n) | O(log n) | O(log n) | O(n) |
| Trie | N/A | O(m) | O(m) | O(m) | O(n·m) |

*At known position, †Amortized average

## Graph Algorithms

| Algorithm | Time | Space | Use Case |
|-----------|------|-------|----------|
| BFS | O(V+E) | O(V) | Shortest path (unweighted) |
| DFS | O(V+E) | O(V) | Explore all, cycle detection |
| Dijkstra | O((V+E) log V) | O(V) | Shortest path (weighted, non-negative) |
| Bellman-Ford | O(V·E) | O(V) | Shortest path (negative weights) |
| Topological Sort | O(V+E) | O(V) | DAG ordering |
| Union-Find | O(α(n)) ≈ O(1) | O(V) | Connected components |
| Kruskal's MST | O(E log E) | O(V) | Minimum spanning tree |

## Common Patterns → Complexity

| Pattern | Time | Space |
|---------|------|-------|
| Two Pointers | O(n) | O(1) |
| Sliding Window | O(n) | O(k) |
| Binary Search | O(log n) | O(1) |
| BFS/DFS (tree) | O(n) | O(h) |
| Backtracking (subsets) | O(2ⁿ) | O(n) |
| Backtracking (permutations) | O(n!) | O(n) |
| DP (1D) | O(n) | O(n) or O(1) |
| DP (2D) | O(n·m) | O(n·m) or O(n) |
