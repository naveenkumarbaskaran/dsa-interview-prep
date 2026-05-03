# Trees

Trees are everywhere in interviews. Master DFS/BFS and you can solve 90% of tree problems.

---

## Traversal Templates

### DFS — Recursive
```python
def dfs(node):
    if not node:
        return
    # Preorder: process BEFORE children
    dfs(node.left)
    # Inorder: process BETWEEN children (BST → sorted order)
    dfs(node.right)
    # Postorder: process AFTER children (bottom-up)
```

### DFS — Iterative (Stack)
```python
def inorder_iterative(root):
    stack, result = [], []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result
```

### BFS — Level Order (Queue)
```python
from collections import deque

def level_order(root):
    if not root: return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result
```

---

## 🔑 Patterns

### Pattern 1: Path Problems (DFS with accumulator)
```python
def max_path_sum(root):
    result = [float('-inf')]
    def dfs(node):
        if not node: return 0
        left = max(dfs(node.left), 0)   # ignore negative paths
        right = max(dfs(node.right), 0)
        result[0] = max(result[0], left + right + node.val)  # path through node
        return max(left, right) + node.val  # path to parent
    dfs(root)
    return result[0]
```

### Pattern 2: Validate BST (Range propagation)
```python
def is_valid_bst(root, lo=float('-inf'), hi=float('inf')):
    if not root: return True
    if not (lo < root.val < hi): return False
    return (is_valid_bst(root.left, lo, root.val) and
            is_valid_bst(root.right, root.val, hi))
```

### Pattern 3: LCA (Lowest Common Ancestor)
```python
def lca(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lca(root.left, p, q)
    right = lca(root.right, p, q)
    if left and right: return root   # p and q on different sides
    return left or right
```

### Pattern 4: Serialize/Deserialize (Preorder + null markers)
```python
def serialize(root):
    if not root: return "N"
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}"
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Pattern |
|---|---------|---------|
| 1 | Maximum Depth | DFS — return max(left, right) + 1 |
| 2 | Same Tree | DFS — compare simultaneously |
| 3 | Invert Binary Tree | DFS — swap children |
| 4 | Subtree of Another Tree | DFS + same-tree check |
| 5 | Diameter of Binary Tree | DFS — track left+right at each node |

### 🟡 Medium
| # | Problem | Pattern |
|---|---------|---------|
| 6 | Level Order Traversal | BFS |
| 7 | Validate BST | Range propagation |
| 8 | Kth Smallest in BST | Inorder traversal |
| 9 | Construct from Preorder/Inorder | Recursive partition |
| 10 | Lowest Common Ancestor | LCA |
| 11 | Binary Tree Right Side View | BFS (last in level) |
| 12 | Count Good Nodes | DFS with max-so-far |

### 🔴 Hard
| # | Problem | Pattern |
|---|---------|---------|
| 13 | Max Path Sum | DFS — path through node vs to parent |
| 14 | Serialize/Deserialize | Preorder + null markers |

---

## 💡 Decision Framework

- **Need level info?** → BFS
- **Need sorted order from BST?** → Inorder DFS
- **Bottom-up computation?** → Postorder DFS
- **Top-down info passing?** → Preorder DFS with parameters
