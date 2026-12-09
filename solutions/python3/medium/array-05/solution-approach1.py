# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-05/problem?isFullScreen=true
# Problem     Array-05
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:03 p.m.
# Technique   summation-and-formatted-division
# Time        O(N)
# Space       O(N)
# Insight     The program calculates the arithmetic mean by accumulating the sum of all elements in the list and dividing by the total count, then formatting the result to two decimal places.
# Interview   Before: "How would you calculate the average of an array?" After: "I would sum the elements and divide by the count, ensuring O(N) time complexity. I must handle the floating-point formatting requirement, specifically the two-decimal precision output format shown in the sample."
# Pitfalls    (1) Failure to format the output string exactly as 'Mean:X.XX' will cause a mismatch with the required output format.  (2) Assuming integer division instead of floating-point division will lead to incorrect mean values in languages like Python 2 or C++.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))
sumval=0
for i in lst:
    sumval=i+sumval
mean=sumval/n
print(f"Mean:{mean:.2f}")
