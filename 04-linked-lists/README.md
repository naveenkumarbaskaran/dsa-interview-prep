# Linked Lists

Pointer manipulation — the classic interview topic. Master the core techniques and every problem becomes manageable.

---

## Core Techniques

### 1. Fast & Slow Pointers (Floyd's)
Detects cycles, finds midpoints, detects intersections.

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow  # middle node
```

### 2. Reversal
In-place linked list reversal — appears in ~30% of LL problems.

```python
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

### 3. Dummy Head
Simplifies edge cases when the head might change.

```python
def remove_elements(head, val):
    dummy = ListNode(0, head)
    prev, curr = dummy, head
    while curr:
        if curr.val == val:
            prev.next = curr.next
        else:
            prev = curr
        curr = curr.next
    return dummy.next
```

### 4. Merge Two Lists
Foundation for merge sort on linked lists.

```python
def merge_two_lists(l1, l2):
    dummy = ListNode()
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Technique |
|---|---------|-----------|
| 1 | Reverse Linked List | Reversal |
| 2 | Merge Two Sorted Lists | Merge + Dummy |
| 3 | Linked List Cycle | Fast/Slow |
| 4 | Remove Nth Node from End | Two pointers (n gap) |

### 🟡 Medium
| # | Problem | Technique |
|---|---------|-----------|
| 5 | Reorder List | Find middle + Reverse + Merge |
| 6 | Add Two Numbers | Carry propagation |
| 7 | Copy List with Random Pointer | Hash map or interleave |
| 8 | LRU Cache | Doubly linked list + Hash map |
| 9 | Find Duplicate Number | Floyd's cycle start |
| 10 | Swap Nodes in Pairs | Pointer rewiring |

### 🔴 Hard
| # | Problem | Technique |
|---|---------|-----------|
| 11 | Merge K Sorted Lists | Min heap + merge |
| 12 | Reverse Nodes in K-Group | Reversal in segments |

---

## 💡 Tips
- **Always draw the pointers** before coding
- **Use dummy node** when head might be deleted/changed
- **Check null**: `while curr and curr.next` prevents NPE
- **Recursive vs iterative**: Know both; iterative is usually preferred (O(1) space)
