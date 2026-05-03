# Mock Interview: Amazon Style

**Format**: 45-60 min, 1-2 problems, often tied to real-world scenarios. Strong emphasis on Leadership Principles.

---

## Problem 1 (30 min) — Medium

### Meeting Rooms II (Minimum Conference Rooms)

Given an array of meeting time intervals `[[start, end], ...]`, find the minimum number of conference rooms required.

*"At Amazon, we optimize resources. How would you help us minimize meeting room costs?"*

**Examples:**
```
Input: [[0,30],[5,10],[15,20]] → Output: 2
Input: [[7,10],[2,4]] → Output: 1
```

<details>
<summary>Solution</summary>

**Pattern**: Sort + Min Heap

```python
import heapq

def min_meeting_rooms(intervals):
    intervals.sort(key=lambda x: x[0])
    heap = []  # tracks end times of ongoing meetings
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heappop(heap)  # reuse room
        heapq.heappush(heap, end)
    return len(heap)
```

**Alternative**: Sweep line with events
```python
def min_meeting_rooms_sweep(intervals):
    events = []
    for s, e in intervals:
        events.append((s, 1))   # meeting starts
        events.append((e, -1))  # meeting ends
    events.sort()
    rooms = max_rooms = 0
    for _, delta in events:
        rooms += delta
        max_rooms = max(max_rooms, rooms)
    return max_rooms
```
</details>

---

## Problem 2 (25 min) — Medium

### LRU Cache

Design a data structure for Least Recently Used (LRU) cache.
- `get(key)` — return value if exists, else -1
- `put(key, value)` — insert or update. If at capacity, evict LRU item.

Both operations must be O(1).

*"How would you design a cache for our product recommendation service?"*

<details>
<summary>Solution</summary>

**Pattern**: Hash Map + Doubly Linked List

```python
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.head, self.tail = Node(), Node()
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_to_front(self, node):
        node.next, node.prev = self.head.next, self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache: return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_front(node)
        return node.val

    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self._add_to_front(node)
        self.cache[key] = node
        if len(self.cache) > self.cap:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
```
</details>

---

## Amazon Leadership Principles in Coding Interviews

| Principle | How It Shows Up |
|-----------|----------------|
| **Customer Obsession** | "What if the user sends invalid input?" |
| **Ownership** | Handling edge cases without being asked |
| **Dive Deep** | Analyzing complexity, discussing trade-offs |
| **Bias for Action** | Start with brute force, then optimize |
| **Frugality** | Optimizing space complexity |
