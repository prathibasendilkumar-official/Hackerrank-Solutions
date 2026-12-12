# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/next-smallest/problem?isFullScreen=true
# Problem     Next Smallest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:00 p.m.
# Technique   nested-loop-linear-scan
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm iterates through each element and performs a linear search on the remaining suffix to identify the first value strictly smaller than the current element.
# Interview   Before: "I would use a nested loop to check every subsequent element for each index." After: "This O(n^2) approach is sufficient given the constraints, as it directly identifies the first smaller element to the right for each index, defaulting to -1 if none exists."
# Pitfalls    (1) The nested loop structure results in O(n^2) time complexity, which may exceed time limits for very large input arrays.  (2) The inner loop range(i + 1, n) correctly excludes the current element, ensuring only subsequent elements are evaluated for the next smallest condition.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))
new = []
for i in range(n):
    res = -1
    for j in range(i + 1, n):
        if lst[j] < lst[i]:
            res = lst[j]
            break
    new.append(str(res))

for val in new:
    print(val, end=" ")
