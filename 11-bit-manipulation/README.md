# Bit Manipulation

Fast, constant-space operations. Know the core tricks — they appear in ~5% of interviews.

---

## Essential Operations

```python
# Check if i-th bit is set
(n >> i) & 1

# Set i-th bit
n | (1 << i)

# Clear i-th bit
n & ~(1 << i)

# Toggle i-th bit
n ^ (1 << i)

# Check if power of 2
n > 0 and (n & (n - 1)) == 0

# Count set bits (Brian Kernighan's)
def count_bits(n):
    count = 0
    while n:
        n &= n - 1  # clears lowest set bit
        count += 1
    return count

# XOR properties:
# a ^ a = 0          (cancel same)
# a ^ 0 = a          (identity)
# a ^ b ^ a = b      (find the single number)
```

---

## Problem Set

| # | Problem | Key Trick |
|---|---------|-----------|
| 1 | Single Number | XOR all elements |
| 2 | Number of 1 Bits | Brian Kernighan's |
| 3 | Counting Bits | dp[i] = dp[i >> 1] + (i & 1) |
| 4 | Reverse Bits | Bit-by-bit extraction |
| 5 | Missing Number | XOR 0..n with array |
| 6 | Sum of Two Integers (no +) | XOR + carry with AND |
