# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/learning-digital-lock/problem?isFullScreen=true
# Problem     Learning Digital Lock
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 04:12 p.m.
# Technique   bitwise-mask-inversion
# Time        O(log n)
# Space       O(log n)
# Insight     The code calculates the bitwise NOT of an integer within the range of its most significant bit by XORing the input with a mask of identical length.
# Interview   Before: "How would you toggle all bits of a number including the MSB?" After: "I use a bitwise mask of length equal to the number's bit length to perform an XOR operation, achieving O(log n) time complexity for any positive integer input."
# Pitfalls    (1) Using a fixed-width mask instead of a dynamic mask based on bit_length will fail for integers of varying sizes.  (2) Failing to account for the most significant bit inclusion requirement leads to incorrect results for numbers that are not powers of two.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input().strip())

bits = n.bit_length()

mask = (1 << bits) - 1

result = n ^ mask
print(result)
