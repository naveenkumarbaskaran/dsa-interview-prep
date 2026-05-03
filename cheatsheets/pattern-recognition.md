# Pattern Recognition Guide

> "I've seen this problem before" → You've seen the **pattern** before.

## Decision Tree: Which Pattern to Use?

```
Is the input sorted (or can be sorted)?
├── Yes → Two Pointers, Binary Search, or Merge
├── No
│   ├── Need O(1) lookup? → Hash Map
│   ├── Contiguous subarray/substring?
│   │   ├── Fixed size → Fixed Sliding Window
│   │   └── Variable size → Variable Sliding Window
│   ├── Tree/graph structure?
│   │   ├── Shortest path → BFS
│   │   ├── Explore all / detect cycle → DFS
│   │   └── Dependencies → Topological Sort
│   ├── "All combinations/permutations" → Backtracking
│   ├── Optimal substructure + overlapping subproblems?
│   │   ├── "Min/max cost" → DP
│   │   ├── "Count ways" → DP
│   │   └── "Is it possible" → DP or Greedy
│   ├── "Next greater/smaller" → Monotonic Stack
│   ├── "Top K" / "Kth largest" → Heap
│   ├── "Prefix matching" → Trie
│   └── "Connected components" → Union-Find
```

## Keyword → Pattern Mapping

| Keywords in Problem | Pattern |
|--------------------|---------|
| "Two numbers that sum to..." | Hash Map / Two Pointers |
| "Subarray with sum/length..." | Sliding Window / Prefix Sum |
| "Longest substring with..." | Sliding Window + Hash Map |
| "All subsets / combinations" | Backtracking |
| "Minimum number of..." | BFS (shortest path) or DP |
| "In how many ways..." | DP |
| "Maximum/minimum ... subarray" | DP (Kadane's) or Sliding Window |
| "Valid parentheses / matching" | Stack |
| "Next greater element" | Monotonic Stack |
| "K closest / K largest" | Heap |
| "Autocomplete / prefix search" | Trie |
| "Number of islands / connected" | BFS/DFS or Union-Find |
| "Schedule / order of tasks" | Topological Sort |
| "Merge intervals" | Sort + Linear Scan |
| "Binary tree / BST" | DFS / BFS |
| "Search in sorted..." | Binary Search |

## Common Problem Transformations

| If the brute force is... | Try... |
|--------------------------|--------|
| O(n²) with nested loops | Two pointers, sliding window, or hash map → O(n) |
| O(n²) checking all pairs | Sorting + binary search → O(n log n) |
| O(2ⁿ) recursive | DP with memoization → O(n²) or O(n·m) |
| O(n!) permutations | Backtracking with pruning |
| Linear search in sorted data | Binary search → O(log n) |

## Interview Problem-Solving Framework

1. **Clarify** (2 min): Input format, constraints, edge cases
2. **Examples** (2 min): Walk through 1-2 examples by hand
3. **Brute force** (1 min): State the obvious solution and its complexity
4. **Optimize** (3 min): Identify the pattern, explain the approach
5. **Code** (15 min): Write clean, readable code
6. **Test** (5 min): Trace through example, check edge cases
7. **Complexity** (1 min): State time and space complexity
