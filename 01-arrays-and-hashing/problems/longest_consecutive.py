"""
Longest Consecutive Sequence — Hash Set Pattern
================================================
Given an unsorted array, find the length of the longest
consecutive elements sequence in O(n) time.

Pattern: Hash Set + only start counting from sequence start
Time: O(n) | Space: O(n)
"""


def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    longest = 0

    for num in num_set:
        # Only start counting if num is the START of a sequence
        if num - 1 not in num_set:
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest


# --- Tests ---
assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4  # [1,2,3,4]
assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
assert longest_consecutive([]) == 0
print("✅ All tests passed")

"""
Key Takeaways:
- The trick: skip numbers that aren't sequence starts (num-1 exists)
- This ensures each number is visited at most twice → O(n)
- Don't sort! That's O(n log n). The hash set approach is O(n).
- Edge: empty array, single element, all same elements
"""
