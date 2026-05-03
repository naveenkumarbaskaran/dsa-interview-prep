# Backtracking

Generate all valid combinations/permutations/subsets by exploring choices and **undoing** (backtracking) when a path won't lead to a solution.

---

## The Universal Template

```python
def backtrack(candidates, path, result, start):
    if is_goal(path):          # Base case: found a valid solution
        result.append(path[:])  # Important: copy the path!
        return

    for i in range(start, len(candidates)):
        # Pruning: skip invalid choices early
        if not is_valid(candidates[i]):
            continue

        path.append(candidates[i])           # Choose
        backtrack(candidates, path, result, i + 1)  # Explore
        path.pop()                            # Un-choose (backtrack)
```

---

## 🔑 Patterns

### Pattern 1: Subsets
```python
def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(path[:])  # every path is a valid subset
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result
```

### Pattern 2: Permutations
```python
def permutations(nums):
    result = []
    def backtrack(path, used):
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack(path, used)
            path.pop()
            used[i] = False
    backtrack([], [False] * len(nums))
    return result
```

### Pattern 3: Combination Sum (reuse allowed)
```python
def combination_sum(candidates, target):
    result = []
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break  # pruning (requires sorted input)
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])  # i, not i+1 (reuse)
            path.pop()
    candidates.sort()
    backtrack(0, [], target)
    return result
```

### Pattern 4: N-Queens
```python
def solve_n_queens(n):
    result = []
    board = [['.' ] * n for _ in range(n)]
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col

    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            board[row][col] = 'Q'
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            backtrack(row + 1)
            board[row][col] = '.'
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)

    backtrack(0)
    return result
```

---

## 📝 Problem Set

### 🟡 Medium
| # | Problem | Variant |
|---|---------|---------|
| 1 | Subsets | All subsets |
| 2 | Subsets II (with duplicates) | Skip duplicates |
| 3 | Permutations | All orderings |
| 4 | Combination Sum | Reuse allowed |
| 5 | Combination Sum II | No reuse, skip duplicates |
| 6 | Letter Combinations of Phone | Fixed choices per position |
| 7 | Palindrome Partitioning | Partition + palindrome check |
| 8 | Word Search | Grid DFS with backtracking |

### 🔴 Hard
| # | Problem | Variant |
|---|---------|---------|
| 9 | N-Queens | Constraint satisfaction |
| 10 | Sudoku Solver | Constraint propagation |
| 11 | Word Search II | Trie-guided backtracking |

---

## 💡 Key Differences

| Variant | Start Index | Used Array | Reuse? |
|---------|-------------|------------|--------|
| Subsets | `i + 1` | No | No |
| Permutations | `0` | Yes | No |
| Combinations (no reuse) | `i + 1` | No | No |
| Combinations (reuse ok) | `i` | No | Yes |
