# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/youngest-oldest/problem?isFullScreen=true
# Problem     Youngest-oldest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:37 p.m.
# Technique   linear-scan-min-max
# Time        O(n)
# Space       O(n)
# Insight     The algorithm performs a single linear pass over the input list to track the minimum and maximum values encountered.
# Interview   Before: "I would sort the array to find the extremes." After: "Sorting takes O(n log n), but a linear scan finds the youngest and oldest in O(n) time, which is optimal for this problem."
# Pitfalls    (1) The code fails to handle the requirement to print Invalid Input for negative ages or negative n.  (2) The initialization of min_val to the first element fails if the input list is empty, causing an IndexError.  (3) The initialization of max_val to 0 incorrectly assumes all ages are non-negative, which contradicts the requirement to detect negative inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
max_val=0
min_val=lst[0]
for i in range(n):
    if lst[i] > max_val:
        max_val=lst[i]
    if lst[i]<min_val:
        min_val=lst[i]
print(f"Youngest={min_val}")
print(f"Oldest={max_val}")
