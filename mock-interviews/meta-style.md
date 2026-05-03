# Mock Interview: Meta Style

**Format**: 45 min, 2 problems (often 1 easy + 1 medium), fast pace. Value clean code highly.

---

## Problem 1 (15 min) — Easy

### Valid Palindrome

Given a string, determine if it is a palindrome considering only alphanumeric characters (case-insensitive).

```
Input: "A man, a plan, a canal: Panama" → True
Input: "race a car" → False
```

<details>
<summary>Solution</summary>

```python
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
```
</details>

---

## Problem 2 (25 min) — Medium

### Lowest Common Ancestor of a Binary Tree

Given a binary tree and two nodes p and q, find their lowest common ancestor.

**Follow-ups:**
1. What if it's a BST? (Exploit sorted property)
2. What if nodes have parent pointers? (Intersection of two linked lists)
3. What if one of the nodes doesn't exist in the tree?

<details>
<summary>Solution</summary>

```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root  # p and q are on different sides
    return left or right
```

**BST version** (exploit sorted property):
```python
def lca_bst(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
```
</details>

---

## Meta Interview Tips

1. **Speed matters** — they expect you to code fast and clean
2. **Follow-ups are key** — always have extensions ready
3. **Test verbally** — trace through your code with the example
4. **No IDE** — practice on whiteboard or plain text editor
