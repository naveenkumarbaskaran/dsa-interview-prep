# Graphs

The most versatile topic. BFS, DFS, topological sort, shortest path, union-find — all here.

---

## Representations

```python
# Adjacency List (most common)
graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}

# From edge list
def build_graph(n, edges):
    graph = {i: [] for i in range(n)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # undirected
    return graph

# Adjacency Matrix (dense graphs)
matrix = [[0] * n for _ in range(n)]
matrix[u][v] = 1  # edge from u to v
```

---

## 🔑 Patterns

### Pattern 1: BFS (Shortest Path, Level-by-level)
```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

### Pattern 2: DFS (Explore deeply, detect cycles)
```python
def dfs(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
```

### Pattern 3: Topological Sort (DAG ordering)
```python
from collections import deque

def topological_sort(n, edges):
    """Kahn's algorithm (BFS-based)."""
    graph = {i: [] for i in range(n)}
    in_degree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    queue = deque(i for i in range(n) if in_degree[i] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == n else []  # empty = cycle detected
```

### Pattern 4: Union-Find (Connected Components)
```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py: return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        self.components -= 1
        return True
```

### Pattern 5: Grid as Graph (island problems)
```python
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # mark visited
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count
```

---

## 📝 Problem Set

### 🟡 Medium
| # | Problem | Pattern |
|---|---------|---------|
| 1 | Number of Islands | Grid DFS/BFS |
| 2 | Clone Graph | BFS/DFS + hash map |
| 3 | Pacific Atlantic Water Flow | Multi-source DFS |
| 4 | Course Schedule | Topological sort (cycle detection) |
| 5 | Course Schedule II | Topological sort (ordering) |
| 6 | Number of Connected Components | Union-Find or DFS |
| 7 | Redundant Connection | Union-Find (detect cycle) |
| 8 | Rotting Oranges | Multi-source BFS |
| 9 | Surrounded Regions | Border DFS |
| 10 | Graph Valid Tree | n-1 edges + connected |

### 🔴 Hard
| # | Problem | Pattern |
|---|---------|---------|
| 11 | Word Ladder | BFS shortest path |
| 12 | Alien Dictionary | Topological sort from comparisons |
| 13 | Shortest Path in Binary Matrix | BFS |
| 14 | Cheapest Flights Within K Stops | Modified Dijkstra/BFS |

---

## 💡 When to Use What

| Signal | Algorithm |
|--------|-----------|
| Shortest path (unweighted) | BFS |
| Shortest path (weighted) | Dijkstra |
| Explore all paths / cycle detection | DFS |
| Dependency ordering | Topological Sort |
| Dynamic connectivity / components | Union-Find |
| Grid traversal | DFS/BFS treating cells as nodes |
