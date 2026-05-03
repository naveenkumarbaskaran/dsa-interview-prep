"""
Two Sum — Hash Map Lookup Pattern
==================================
Given an array of integers nums and an integer target,
return indices of the two numbers that add up to target.

Pattern: Hash Map for O(1) complement lookup
Time: O(n) | Space: O(n)
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


# --- Tests ---
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]
print("✅ All tests passed")


"""
Key Takeaways:
- Single pass: check complement first, then store current
- Edge case: same element used twice → store after check
- Follow-up: What if sorted? → Two pointers O(1) space
"""
