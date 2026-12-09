# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-03-1/problem?isFullScreen=true
# Problem     Array-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:40 p.m.
# Technique   linear-scan-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm maintains a running maximum by iterating through the list and updating the tracker whenever a larger element is encountered.
# Interview   Before: "I will sort the array to find the maximum." After: "Sorting is unnecessary; a linear scan with O(n) time complexity is sufficient to find the maximum element in a single pass."
# Pitfalls    (1) Initializing max_val to 0 fails if all input integers are negative, as the result will incorrectly return 0 instead of the actual maximum.  (2) The input reading loop assumes each integer is on a new line, which may cause errors if the input format provides multiple integers on a single line.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
for i in range(n):
    l.append(int(input()))
max_val=0
for i in l:
    if i>max_val:
        max_val=i
print(f"Max={max_val}")
