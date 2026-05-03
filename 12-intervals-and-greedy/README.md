# Intervals & Greedy

Pattern-based problems where sorting + greedy gives optimal results.

---

## Interval Patterns

### Merge Overlapping Intervals
```python
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

### Insert Interval
```python
def insert(intervals, new):
    result = []
    for i, (s, e) in enumerate(intervals):
        if new[1] < s:
            result.append(new)
            return result + intervals[i:]
        elif new[0] > e:
            result.append([s, e])
        else:
            new = [min(new[0], s), max(new[1], e)]
    result.append(new)
    return result
```

### Minimum Meeting Rooms (Sweep Line)
```python
import heapq
def min_meeting_rooms(intervals):
    intervals.sort(key=lambda x: x[0])
    heap = []  # end times
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heappop(heap)
        heapq.heappush(heap, end)
    return len(heap)
```

---

## Greedy Patterns

### Activity Selection / Non-overlapping Intervals
```python
def erase_overlap(intervals):
    intervals.sort(key=lambda x: x[1])  # sort by END
    count = 0
    prev_end = float('-inf')
    for start, end in intervals:
        if start >= prev_end:
            prev_end = end
        else:
            count += 1  # remove this interval
    return count
```

### Jump Game
```python
def can_jump(nums):
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + jump)
    return True
```

---

## Problem Set

| # | Problem | Pattern |
|---|---------|---------|
| 1 | Merge Intervals | Sort + merge |
| 2 | Insert Interval | Scan + merge |
| 3 | Non-overlapping Intervals | Greedy (sort by end) |
| 4 | Meeting Rooms | Sort + check overlap |
| 5 | Meeting Rooms II | Min heap |
| 6 | Jump Game | Greedy reach |
| 7 | Jump Game II | BFS-style greedy |
| 8 | Gas Station | Greedy circular |
| 9 | Task Scheduler | Greedy + math |
