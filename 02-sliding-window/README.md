# Sliding Window

The most elegant pattern for subarray/substring problems with contiguous constraints.

---

## Core Concept

A **window** is a contiguous subarray/substring. Instead of recalculating from scratch for every position, **slide** the window by adding one element and removing one.

Two types:
1. **Fixed-size window** — window size is given (e.g., "max sum of subarray of size k")
2. **Variable-size window** — find optimal window size (e.g., "smallest subarray with sum ≥ target")

---

## 🔑 Patterns

### Pattern 1: Fixed-Size Sliding Window
```python
def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]  # slide: add right, remove left
        max_sum = max(max_sum, window_sum)
    return max_sum
```

### Pattern 2: Variable-Size — Expand & Shrink
```python
def min_subarray_len(target, nums):
    """Smallest subarray with sum >= target."""
    left = 0
    curr_sum = 0
    min_len = float('inf')
    for right in range(len(nums)):
        curr_sum += nums[right]           # expand
        while curr_sum >= target:          # shrink while valid
            min_len = min(min_len, right - left + 1)
            curr_sum -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0
```

### Pattern 3: Sliding Window + Hash Map (String problems)
```python
def length_of_longest_substring(s):
    """Longest substring without repeating characters."""
    char_index = {}
    left = 0
    max_len = 0
    for right, char in enumerate(s):
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1   # shrink past duplicate
        char_index[char] = right
        max_len = max(max_len, right - left + 1)
    return max_len
```

### Pattern 4: Sliding Window with Counter (Anagram/Permutation matching)
```python
from collections import Counter

def find_anagrams(s, p):
    """Find all anagram start indices of p in s."""
    if len(p) > len(s): return []
    p_count = Counter(p)
    s_count = Counter(s[:len(p)])
    result = []
    if s_count == p_count:
        result.append(0)
    for i in range(len(p), len(s)):
        s_count[s[i]] += 1                    # add right
        left_char = s[i - len(p)]
        s_count[left_char] -= 1               # remove left
        if s_count[left_char] == 0:
            del s_count[left_char]
        if s_count == p_count:
            result.append(i - len(p) + 1)
    return result
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 1 | Max Sum Subarray of Size K | Fixed window | Slide: add right, subtract left |
| 2 | Best Time to Buy and Sell Stock | Variable window | Track min price, max profit |

### 🟡 Medium
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 3 | Longest Substring Without Repeating | Variable + Hash Map | Shrink past duplicate |
| 4 | Max Consecutive Ones III | Variable (at most K flips) | Count zeros in window ≤ K |
| 5 | Permutation in String | Fixed + Counter | Compare frequency maps |
| 6 | Find All Anagrams | Fixed + Counter | Slide and compare counters |
| 7 | Fruit Into Baskets | Variable + Hash Map | At most 2 distinct elements |
| 8 | Longest Repeating Character Replacement | Variable | window - max_freq ≤ k |
| 9 | Minimum Size Subarray Sum | Variable (shrink) | Shrink when sum ≥ target |

### 🔴 Hard
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 10 | Minimum Window Substring | Variable + Counter | Track "have" vs "need" counts |
| 11 | Sliding Window Maximum | Fixed + Monotonic Deque | Deque maintains decreasing order |
| 12 | Substring with Concatenation | Fixed + Counter | Window size = word_len * num_words |

---

## 💡 When to Use Sliding Window?

✅ Use when:
- Problem involves **contiguous** subarray/substring
- You need min/max/count of something in a window
- "At most K distinct", "sum ≥ target", "no repeating characters"

❌ Don't use when:
- Elements don't need to be contiguous (use DP/backtracking)
- Order doesn't matter (use sorting/hash map)
