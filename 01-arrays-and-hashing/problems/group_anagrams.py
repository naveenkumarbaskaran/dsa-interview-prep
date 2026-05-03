"""
Group Anagrams — Hash Map + Canonical Key Pattern
==================================================
Given an array of strings, group the anagrams together.

Pattern: Use sorted string or character count tuple as hash key
Time: O(n * k log k) where k = max string length | Space: O(n * k)
"""


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = {}  # canonical form -> list of anagrams
    for s in strs:
        key = tuple(sorted(s))  # or use char count tuple
        groups.setdefault(key, []).append(s)
    return list(groups.values())


def group_anagrams_optimal(strs: list[str]) -> list[list[str]]:
    """O(n * k) using character count as key."""
    groups = {}
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        key = tuple(count)
        groups.setdefault(key, []).append(s)
    return list(groups.values())


# --- Tests ---
result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
assert len(result) == 3
print("✅ All tests passed")

"""
Key Takeaways:
- Anagram detection: sorted(word) or char frequency as key
- O(n*k) possible with count array instead of sorting
- Interview tip: Discuss both approaches, implement the cleaner one
"""
