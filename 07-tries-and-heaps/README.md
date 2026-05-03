# Tries & Heaps

Two specialized structures that appear frequently: Tries for prefix operations, Heaps for top-K and ordering.

---

## Trie (Prefix Tree)

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._find(prefix) is not None

    def _find(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
```

---

## Heap (Priority Queue)

```python
import heapq

# Min heap (default in Python)
heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
smallest = heapq.heappop(heap)  # 1

# Max heap: negate values
heapq.heappush(heap, -5)
largest = -heapq.heappop(heap)  # 5

# Top K smallest
top_k = heapq.nsmallest(k, nums)

# Top K largest
top_k = heapq.nlargest(k, nums)

# Heapify existing list: O(n)
heapq.heapify(nums)
```

### Merge K Sorted Lists
```python
def merge_k_lists(lists):
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst.val, i, lst))
    dummy = ListNode()
    tail = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```

### Two Heaps (Median Finder)
```python
class MedianFinder:
    def __init__(self):
        self.small = []  # max heap (negated)
        self.large = []  # min heap

    def add_num(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```

---

## 📝 Problem Set

### Trie Problems
| # | Problem | Key Insight |
|---|---------|-------------|
| 1 | Implement Trie | Character-by-character insertion/search |
| 2 | Word Search II | Trie + DFS on grid |
| 3 | Design Add and Search Words | Trie + DFS for '.' wildcard |

### Heap Problems
| # | Problem | Key Insight |
|---|---------|-------------|
| 4 | Kth Largest Element | Min heap of size K |
| 5 | Top K Frequent Elements | Heap or bucket sort |
| 6 | Merge K Sorted Lists | Min heap of heads |
| 7 | Find Median from Stream | Two heaps |
| 8 | Task Scheduler | Max heap + cooldown |
| 9 | K Closest Points to Origin | Max heap of size K |
