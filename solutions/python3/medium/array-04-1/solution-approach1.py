# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:57 p.m.
# Technique   two-pass-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies the maximum value in a first pass and then finds the largest value strictly less than the maximum in a second pass.
# Interview   Before: "I would sort the array and pick the second to last element." After: "Sorting takes O(n log n), but we can achieve O(n) time by performing two linear passes to track the maximum and the second-largest value, handling the input size n efficiently."
# Pitfalls    (1) The code fails if all elements in the array are identical, as scnd_max will remain zero.  (2) The code assumes all input integers are positive, as max_val and scnd_max are initialized to zero.  (3) The code requires n inputs to be provided on separate lines, which may conflict with input formats providing space-separated values.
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
scnd_max=0
for i in l:
    if i>scnd_max and i!=max_val:
        scnd_max=i
print(f"The Second Largest Number is {scnd_max}")
