# Mock Interview: Google Style

**Format**: 45 min, 1-2 problems, emphasis on optimal solutions and clean code.

---

## Problem 1 (25 min) — Medium

### Longest Substring Without Repeating Characters

Given a string `s`, find the length of the longest substring without repeating characters.

**Examples:**
```
Input: "abcabcbb" → Output: 3 ("abc")
Input: "bbbbb"    → Output: 1 ("b")
Input: "pwwkew"   → Output: 3 ("wke")
```

**Follow-ups:**
1. What if the string contains Unicode characters?
2. Can you solve it in one pass?
3. What's the time and space complexity?

<details>
<summary>Solution</summary>

**Pattern**: Sliding Window + Hash Map

```python
def length_of_longest_substring(s):
    char_index = {}
    left = max_len = 0
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        char_index[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len
```

**Time**: O(n), **Space**: O(min(m, n)) where m = charset size
</details>

---

## Problem 2 (20 min) — Medium/Hard

### Design a Time-Based Key-Value Store

Design a time-based key-value store that supports:
- `set(key, value, timestamp)` — stores the value with the given timestamp
- `get(key, timestamp)` — returns the value with the largest timestamp ≤ given timestamp

**Follow-ups:**
1. What if get is called much more than set?
2. How does it work if timestamps are not strictly increasing?
3. Can you optimize with binary search?

<details>
<summary>Solution</summary>

**Pattern**: Hash Map + Binary Search

```python
from bisect import bisect_right

class TimeMap:
    def __init__(self):
        self.store = {}  # key -> [(timestamp, value)]

    def set(self, key, value, timestamp):
        self.store.setdefault(key, []).append((timestamp, value))

    def get(self, key, timestamp):
        if key not in self.store:
            return ""
        entries = self.store[key]
        idx = bisect_right(entries, (timestamp, chr(127))) - 1
        return entries[idx][1] if idx >= 0 else ""
```

**Time**: set O(1), get O(log n) | **Space**: O(n)
</details>

---

## Interviewer Evaluation Criteria

| Criteria | Weight | What They Look For |
|----------|--------|--------------------|
| Problem Solving | 30% | Identifying patterns, optimization approach |
| Code Quality | 25% | Clean, readable, well-structured |
| Communication | 20% | Thinking aloud, asking clarifying questions |
| Testing | 15% | Edge cases, tracing through examples |
| Complexity Analysis | 10% | Correct time/space analysis |
