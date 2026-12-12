# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/subarray-17/problem?isFullScreen=true
# Problem     Subarray 17
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:22 a.m.
# Technique   nested-loop-brute-force
# Time        O(n^2)
# Space       O(1)
# Insight     The algorithm iterates through all possible subarrays by fixing the starting index and calculating the cumulative sum for every ending index to identify those matching the target k.
# Interview   Before: "I will use a hash map to track prefix sums for O(n) time." After: "Given the constraints and simplicity, I implemented an O(n^2) brute-force approach that checks every subarray sum, which is sufficient for n up to 2*10^4 in this specific environment."
# Pitfalls    (1) The O(n^2) time complexity may exceed the execution time limit for the maximum input size of 2*10^4.  (2) The nested loop structure fails to utilize prefix sum optimization, leading to redundant calculations for overlapping subarrays.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))
k = int(input())
count = 0
for i in range(n):
   curr_sum=0
   for j in range(i,n):
    curr_sum+=lst[j]
    if curr_sum==k:
        count+=1
print(count)
