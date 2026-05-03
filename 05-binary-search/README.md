# Binary Search

Not just "search in sorted array" — it's about **reducing the search space by half**.

---

## Core Template

```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2  # avoid overflow
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

---

## 🔑 Patterns

### Pattern 1: Find Exact Value
Standard binary search as above.

### Pattern 2: Find Boundary (First/Last occurrence)
```python
def first_occurrence(nums, target):
    left, right = 0, len(nums) - 1
    result = -1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            result = mid
            right = mid - 1  # keep searching left
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result
```

### Pattern 3: Search on Answer (Min/Max optimization)
```python
def min_eating_speed(piles, h):
    """Koko eating bananas — binary search on answer."""
    left, right = 1, max(piles)
    while left < right:
        mid = left + (right - left) // 2
        hours = sum((p + mid - 1) // mid for p in piles)  # ceil division
        if hours <= h:
            right = mid      # try smaller speed
        else:
            left = mid + 1   # need faster speed
    return left
```

### Pattern 4: Rotated Sorted Array
```python
def search_rotated(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Pattern |
|---|---------|---------|
| 1 | Binary Search | Exact value |
| 2 | Search Insert Position | Boundary (bisect_left) |
| 3 | First Bad Version | Boundary |

### 🟡 Medium
| # | Problem | Pattern |
|---|---------|---------|
| 4 | Search in Rotated Sorted Array | Rotated |
| 5 | Find Minimum in Rotated Array | Rotated |
| 6 | Koko Eating Bananas | Search on answer |
| 7 | Search a 2D Matrix | Flatten mentally |
| 8 | Find Peak Element | Binary search on condition |
| 9 | Capacity to Ship Packages | Search on answer |
| 10 | Time Based Key-Value Store | Upper bound |

### 🔴 Hard
| # | Problem | Pattern |
|---|---------|---------|
| 11 | Median of Two Sorted Arrays | Binary search on partition |
| 12 | Split Array Largest Sum | Search on answer |

---

## 💡 Key Insight

If you can define a **monotonic predicate** (false, false, ..., true, true, ...), you can binary search on it. The "search on answer" pattern is extremely powerful and appears in many hard problems.
