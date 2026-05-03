# Python Tricks for Coding Interviews

## Collections
```python
from collections import Counter, defaultdict, deque, OrderedDict

# Counter
c = Counter("aabbbcc")     # Counter({'b': 3, 'a': 2, 'c': 2})
c.most_common(2)            # [('b', 3), ('a', 2)]

# defaultdict
graph = defaultdict(list)
graph[0].append(1)          # no KeyError

# deque (O(1) both ends)
q = deque([1, 2, 3])
q.appendleft(0)             # [0, 1, 2, 3]
q.popleft()                 # 0
```

## Sorting
```python
# Custom sort
intervals.sort(key=lambda x: (x[0], -x[1]))

# Sort with multiple criteria
students.sort(key=lambda s: (-s.gpa, s.name))

# bisect for binary search
from bisect import bisect_left, bisect_right, insort
pos = bisect_left(sorted_arr, target)  # leftmost insertion point
insort(sorted_arr, val)                 # insert maintaining sort
```

## Iteration Tricks
```python
# enumerate with start index
for i, val in enumerate(nums, start=1):

# zip for parallel iteration
for a, b in zip(list1, list2):

# itertools
from itertools import combinations, permutations, product, accumulate
list(combinations([1,2,3], 2))  # [(1,2), (1,3), (2,3)]
list(accumulate([1,2,3,4]))     # [1, 3, 6, 10] (prefix sum)
```

## String Tricks
```python
# Check palindrome
s == s[::-1]

# Character frequency
[0] * 26  # manual counting for a-z
ord('a')  # 97
chr(97)   # 'a'

# Join is faster than concatenation
result = ''.join(chars)  # O(n) vs O(n²) for +=
```

## Math Shortcuts
```python
# Ceiling division without importing
ceil_div = (a + b - 1) // b  # equivalent to math.ceil(a/b)

# Integer division (Python truncates toward negative infinity)
int(a / b)  # truncates toward zero (for interview problems)

# Infinity
float('inf'), float('-inf')

# GCD
from math import gcd
gcd(12, 8)  # 4

# Power with mod
pow(base, exp, mod)  # faster than (base ** exp) % mod
```

## Heap Tricks
```python
import heapq

# Max heap: negate values
heapq.heappush(heap, -val)
max_val = -heapq.heappop(heap)

# Heap with custom comparison
heapq.heappush(heap, (priority, index, item))  # tuple comparison

# Heapify: O(n) vs n*push: O(n log n)
heapq.heapify(list)
```

## Set Operations
```python
a = {1, 2, 3}
b = {2, 3, 4}
a | b   # union: {1, 2, 3, 4}
a & b   # intersection: {2, 3}
a - b   # difference: {1}
a ^ b   # symmetric difference: {1, 4}
```

## Matrix Tricks
```python
# Create m x n matrix
matrix = [[0] * n for _ in range(m)]  # NOT [[0]*n]*m (shared refs!)

# Transpose
transposed = list(zip(*matrix))

# Rotate 90° clockwise
rotated = [list(row) for row in zip(*matrix[::-1])]

# 4-directional neighbors
for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
    nr, nc = r + dr, c + dc
```

## Common Gotchas
```python
# Mutable default args
def f(x, lst=None):  # NOT lst=[]
    lst = lst or []

# Integer division
-7 // 2  == -4  # Python floors! Use int(-7/2) for truncation → -3

# Copy nested structures
import copy
deep = copy.deepcopy(matrix)
# Or for 1D: new_list = old_list[:]
```
