# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/stock-span-12/problem?isFullScreen=true
# Problem     Stock span 12
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:30 p.m.
# Technique   nested-loop-linear-scan
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm calculates the span for each day by scanning backwards from the current index until it encounters a price strictly greater than the current price or reaches the beginning of the array.
# Interview   Before: "I would use a stack to optimize this to O(n)." After: "Given the constraints and the current O(n^2) implementation, I am iterating backwards for each element to find the first greater price, which is sufficient for smaller inputs but inefficient for large datasets."
# Pitfalls    (1) The O(n^2) time complexity will exceed time limits for large values of n.  (2) The nested loop structure incorrectly assumes that scanning backwards is always optimal for finding the span.  (3) The implementation fails to utilize a monotonic stack to achieve linear time complexity.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
l = []
for i in range(n):
    x = int(input())
    l.append(x)

lst = []
for i in range(n):
    span = 1
    j = i - 1
    while j >= 0 and l[j] <= l[i]:
        span += 1
        j -= 1
    lst.append(span)

for s in lst:
    print(s)
