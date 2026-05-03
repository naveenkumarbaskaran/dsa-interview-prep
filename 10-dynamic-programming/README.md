# Dynamic Programming

The hardest interview topic — but it's just **recursion + memoization**. Master the framework, not individual problems.

---

## The DP Framework (5 Steps)

1. **Define state**: What information do I need to make a decision? → `dp[i]`, `dp[i][j]`
2. **Base case**: What's the answer for the smallest subproblem?
3. **Recurrence**: How does `dp[i]` relate to smaller subproblems?
4. **Direction**: Bottom-up (tabulation) or top-down (memoization)?
5. **Optimize space**: Can I reduce from 2D → 1D, or O(n) → O(1)?

---

## 🔑 Patterns

### Pattern 1: Linear DP (1D)

**Climbing Stairs / Fibonacci**
```python
def climb_stairs(n):
    if n <= 2: return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1
```

**House Robber**
```python
def rob(nums):
    # dp[i] = max money robbing houses[0..i]
    # dp[i] = max(dp[i-1], dp[i-2] + nums[i])
    prev2, prev1 = 0, 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1
```

**Longest Increasing Subsequence**
```python
def length_of_lis(nums):
    # O(n log n) with patience sorting
    from bisect import bisect_left
    tails = []
    for num in nums:
        pos = bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    return len(tails)
```

### Pattern 2: Knapsack DP

**0/1 Knapsack**
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for w in range(capacity, weights[i] - 1, -1):  # reverse!
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]
```

**Coin Change (Unbounded Knapsack)**
```python
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
```

### Pattern 3: 2D DP (Grid / Two Sequences)

**Unique Paths**
```python
def unique_paths(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[-1]
```

**Longest Common Subsequence**
```python
def lcs(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

**Edit Distance**
```python
def min_distance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

### Pattern 4: Interval DP
```python
def burst_balloons(nums):
    nums = [1] + nums + [1]
    n = len(nums)
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            for k in range(left + 1, right):
                dp[left][right] = max(
                    dp[left][right],
                    dp[left][k] + dp[k][right] + nums[left] * nums[k] * nums[right]
                )
    return dp[0][n-1]
```

---

## 📝 Problem Set

### 🟢 Easy
| # | Problem | Category |
|---|---------|----------|
| 1 | Climbing Stairs | Linear DP (fibonacci) |
| 2 | Min Cost Climbing Stairs | Linear DP |

### 🟡 Medium
| # | Problem | Category |
|---|---------|----------|
| 3 | House Robber | Linear DP |
| 4 | House Robber II | Circular linear DP |
| 5 | Coin Change | Unbounded knapsack |
| 6 | Longest Increasing Subsequence | LIS |
| 7 | Unique Paths | Grid DP |
| 8 | Longest Common Subsequence | Two-sequence DP |
| 9 | Word Break | Linear DP + hash set |
| 10 | Partition Equal Subset Sum | 0/1 Knapsack |
| 11 | Target Sum | 0/1 Knapsack |
| 12 | Decode Ways | Linear DP |
| 13 | Maximum Product Subarray | Track min and max |
| 14 | Palindromic Substrings | Expand around center or 2D DP |

### 🔴 Hard
| # | Problem | Category |
|---|---------|----------|
| 15 | Edit Distance | Two-sequence DP |
| 16 | Regular Expression Matching | Two-sequence DP |
| 17 | Burst Balloons | Interval DP |
| 18 | Longest Valid Parentheses | Linear DP or stack |

---

## 💡 DP Pattern Cheat Sheet

| If you see... | Think... |
|---------------|----------|
| "Minimum/maximum cost/profit" | DP optimization |
| "In how many ways" | DP counting |
| "Is it possible" | DP boolean |
| "Longest/shortest subsequence" | 1D or 2D DP |
| "Items with weight/value, limited capacity" | Knapsack |
| "Two strings, find relationship" | 2D DP |
| Can't reorder elements | Subarray/subsequence DP |
