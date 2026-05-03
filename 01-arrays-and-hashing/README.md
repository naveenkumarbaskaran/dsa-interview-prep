# Arrays & Hashing

The foundation of almost every DSA problem. Master these patterns first.

---

## Core Concepts

### Arrays
- Contiguous memory → O(1) access by index
- Insertion/deletion at arbitrary position → O(n) due to shifting
- Python lists are dynamic arrays (amortized O(1) append)

### Hash Maps (Dictionaries)
- O(1) average lookup, insert, delete
- Trade space for time — the most common optimization
- Collision handling: chaining vs open addressing

---

## 🔑 Patterns

### Pattern 1: Hash Map for O(1) Lookup
**When to use**: "Find if X exists", "Find complement", "Count occurrences"

```python
# Template: Two Sum pattern
def two_sum(nums, target):
    seen = {}  # val -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
```

### Pattern 2: Frequency Counter
**When to use**: "Most frequent", "Anagram", "Top K"

```python
from collections import Counter

def top_k_frequent(nums, k):
    count = Counter(nums)
    return [x for x, _ in count.most_common(k)]
```

### Pattern 3: Prefix Sum
**When to use**: "Subarray sum equals K", "Range sum queries"

```python
def subarray_sum(nums, k):
    prefix_count = {0: 1}  # prefix_sum -> count
    curr_sum, result = 0, 0
    for num in nums:
        curr_sum += num
        result += prefix_count.get(curr_sum - k, 0)
        prefix_count[curr_sum] = prefix_count.get(curr_sum, 0) + 1
    return result
```

### Pattern 4: In-place Array Manipulation
**When to use**: "O(1) extra space", "Remove duplicates", "Move zeroes"

```python
def move_zeroes(nums):
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1
```

### Pattern 5: Bucket Sort (when range is bounded)
**When to use**: "Top K frequent", values in known range

```python
def top_k_frequent_bucket(nums, k):
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
        buckets[freq].append(num)
    result = []
    for i in range(len(buckets) - 1, -1, -1):
        result.extend(buckets[i])
        if len(result) >= k:
            return result[:k]
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 1 | [Two Sum](problems/two_sum.py) | Hash Map Lookup | Store complement while iterating |
| 2 | [Contains Duplicate](problems/contains_duplicate.py) | Hash Set | Set size vs array size |
| 3 | [Valid Anagram](problems/valid_anagram.py) | Frequency Counter | Compare character counts |
| 4 | [Move Zeroes](problems/move_zeroes.py) | In-place (read/write pointer) | Write pointer tracks next non-zero position |

### 🟡 Medium
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 5 | [Group Anagrams](problems/group_anagrams.py) | Hash Map + Sorting/Counting | sorted(word) or char count tuple as key |
| 6 | [Top K Frequent](problems/top_k_frequent.py) | Bucket Sort / Heap | Frequency as index |
| 7 | [Product Except Self](problems/product_except_self.py) | Prefix/Suffix Product | Two passes: left product, right product |
| 8 | [Subarray Sum Equals K](problems/subarray_sum_k.py) | Prefix Sum + Hash Map | prefix_sum - k in seen |
| 9 | [Longest Consecutive Sequence](problems/longest_consecutive.py) | Hash Set | Only start counting from sequence start |
| 10 | [Encode/Decode Strings](problems/encode_decode.py) | Length Prefix | `len#string` encoding |

### 🔴 Hard
| # | Problem | Pattern | Key Insight |
|---|---------|---------|-------------|
| 11 | [First Missing Positive](problems/first_missing_positive.py) | Cyclic Sort / Index as Hash | Place each number at its index |
| 12 | [Minimum Window Substring](problems/min_window_substring.py) | Sliding Window + Hash Map | Shrink window when valid |

---

## ⚡ Complexity Summary

| Pattern | Time | Space |
|---------|------|-------|
| Hash Map Lookup | O(n) | O(n) |
| Frequency Counter | O(n) | O(n) |
| Prefix Sum | O(n) | O(n) |
| In-place Manipulation | O(n) | O(1) |
| Bucket Sort | O(n) | O(n) |

---

## 💡 Interview Tips
- **Always consider hash map first** when you need to speed up lookups
- **Prefix sum** is the go-to for subarray sum problems
- **Sort first** if order doesn't matter and it simplifies the problem
- **Clarify**: Can the array have duplicates? Negatives? Is it sorted?
