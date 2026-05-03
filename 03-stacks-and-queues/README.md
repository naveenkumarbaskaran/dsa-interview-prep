# Stacks & Queues

Essential for parsing, ordering, and BFS traversal problems.

---

## Core Concepts

| Structure | Principle | Python | Key Operations |
|-----------|-----------|--------|----------------|
| Stack | LIFO | `list` or `deque` | push, pop, peek → O(1) |
| Queue | FIFO | `deque` | enqueue, dequeue → O(1) |
| Monotonic Stack | Maintains sorted order | `list` | Next greater/smaller element |

---

## 🔑 Patterns

### Pattern 1: Matching / Validation (Parentheses)
```python
def is_valid(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    return len(stack) == 0
```

### Pattern 2: Monotonic Stack (Next Greater Element)
```python
def next_greater_element(nums):
    """For each element, find the next element that is greater."""
    n = len(nums)
    result = [-1] * n
    stack = []  # indices, maintaining decreasing order of values
    for i in range(n):
        while stack and nums[i] > nums[stack[-1]]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)
    return result
```

### Pattern 3: Min Stack (O(1) getMin)
```python
class MinStack:
    def __init__(self):
        self.stack = []      # (value, current_min)

    def push(self, val):
        curr_min = min(val, self.stack[-1][1] if self.stack else val)
        self.stack.append((val, curr_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]
```

### Pattern 4: Stack for Expression Evaluation
```python
def eval_rpn(tokens):
    """Evaluate Reverse Polish Notation."""
    stack = []
    ops = {'+': lambda a, b: a + b, '-': lambda a, b: a - b,
           '*': lambda a, b: a * b, '/': lambda a, b: int(a / b)}
    for token in tokens:
        if token in ops:
            b, a = stack.pop(), stack.pop()
            stack.append(ops[token](a, b))
        else:
            stack.append(int(token))
    return stack[0]
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Pattern |
|---|---------|---------|
| 1 | Valid Parentheses | Matching |
| 2 | Min Stack | Auxiliary tracking |
| 3 | Implement Queue using Stacks | Two stacks |

### 🟡 Medium
| # | Problem | Pattern |
|---|---------|---------|
| 4 | Daily Temperatures | Monotonic stack (next warmer day) |
| 5 | Evaluate RPN | Stack evaluation |
| 6 | Decode String | Nested stack (push on `[`, pop on `]`) |
| 7 | Asteroid Collision | Stack simulation |
| 8 | Car Fleet | Sort + monotonic stack |
| 9 | Online Stock Span | Monotonic stack |

### 🔴 Hard
| # | Problem | Pattern |
|---|---------|---------|
| 10 | Largest Rectangle in Histogram | Monotonic stack |
| 11 | Trapping Rain Water | Monotonic stack or two pointers |
| 12 | Basic Calculator | Stack + recursive parsing |

---

## 💡 Pattern Recognition

- **"Next greater/smaller"** → Monotonic Stack
- **"Matching brackets/tags"** → Stack
- **"Evaluate expression"** → Stack
- **"Level-order traversal"** → Queue (BFS)
- **"Sliding window maximum"** → Monotonic Deque
