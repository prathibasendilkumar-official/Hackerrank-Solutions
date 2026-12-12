# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/minimum-sum-16/problem?isFullScreen=true
# Problem      Minimum Sum
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:55 p.m.
# Technique   sorting-greedy-rearrangement
# Time        O(N log N)
# Space       O(N)
# Insight     The minimum sum of products is achieved by pairing the smallest elements of one array with the largest elements of the other array.
# Interview   Before: "How would you minimize the sum of products for two arrays?" After: "By sorting one array in ascending order and the other in descending order, we can pair elements greedily to achieve the minimum sum in O(N log N) time."
# Pitfalls    (1) Sorting both arrays in the same order results in the maximum possible sum rather than the minimum.  (2) Failing to handle the input size N correctly when reading the arrays from standard input.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STD
n=int(input())
a=sorted(list(map(int,input().split())))
b=sorted(list(map(int,input().split())),reverse=True)
s=0
for i in range(n):
    s+=a[i]*b[i]
print(s)
    
