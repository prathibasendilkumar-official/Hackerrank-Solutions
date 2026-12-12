# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/second-largest-element-80/problem?isFullScreen=true
# Problem     Second Largest Element 80
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:33 p.m.
# Technique   single-pass-two-max-variables
# Time        O(N)
# Space       O(1)
# Insight     The algorithm maintains two variables to track the largest and second-largest distinct values encountered during a single linear scan of the input array.
# Interview   Before: "I would sort the array and pick the second to last element." After: "Sorting takes O(N log N), but we can achieve O(N) time and O(1) space by tracking the two largest distinct values in one pass, handling the case where fewer than two distinct elements exist by returning -1."
# Pitfalls    (1) Failing to handle the case where all elements are identical, which results in the second-largest variable remaining at negative infinity.  (2) Incorrectly updating the second-largest variable when the current element is equal to the largest, violating the requirement for distinct values.  (3) Using an incorrect initial value for the trackers that might conflict with valid input values within the range of -10^9 to 10^9.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
m1,m2=float('-inf'),float('-inf')
for i in l:
    if m1<i:
        m2=m1
        m1=i
    elif m2<i and i<m1:
        m2=i
print(m2 if m2!=float('-inf') else -1)
