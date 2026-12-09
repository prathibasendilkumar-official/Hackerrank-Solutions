# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-06/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:14 p.m.
# Technique   linear-search-formatted-output
# Time        O(n)
# Space       O(n)
# Insight     The algorithm performs a linear scan of the building list to identify the first index matching the target door number and formats the output with a three-digit zero-padded string.
# Interview   Before: "How would you locate a specific element in an unsorted list?" After: "I would use a linear search to find the first occurrence in O(n) time, ensuring the index is formatted as a three-digit string or returning -1 if the target is absent."
# Pitfalls    (1) The code assumes the input list length matches the provided integer n, which may cause index errors if the input stream is malformed.  (2) The output format requires exactly three digits for the index, which will fail to meet the specification if the index exceeds 999.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))
dr = int(input())
def door():
    for i in range(n):
        if lst[i] == dr:
            print(f"Door Number is {i:03d}-DN")
            return
    print(-1)


door()
