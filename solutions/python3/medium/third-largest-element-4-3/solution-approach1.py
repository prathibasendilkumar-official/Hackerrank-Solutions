# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/third-largest-element-4-3/problem?isFullScreen=true
# Problem     Third Largest Element 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 03:53 p.m.
# Technique   three-pass-max-search
# Time        O(N)
# Space       O(N)
# Insight     The algorithm identifies the three largest distinct values by performing three separate linear passes over the input array to track the maximum, second maximum, and third maximum values respectively.
# Interview   Before: "I would sort the array and pick the third element." After: "Sorting takes O(N log N), but we can achieve O(N) by performing three linear passes to find the distinct maximums, which handles the requirement for distinct scores efficiently."
# Pitfalls    (1) The code fails to handle cases where fewer than three distinct elements exist by returning -1, which is the correct behavior per the problem statement.  (2) The implementation assumes the input array is non-empty, which is consistent with the constraint 1 ≤ N ≤ 10^5.  (3) The logic relies on three separate passes, which is less efficient than a single-pass approach but remains within the O(N) time complexity requirement.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
lst=list(map(int,input().split()))

max_val=lst[0]
for i in lst:
    if i>max_val:
        max_val=i

scnd_max=None
for i in lst:
    if i!=max_val:
        if scnd_max==None or i>scnd_max:
            scnd_max=i

thrd_max=None
for i in lst:
    if i!=max_val and i!=scnd_max:
        if thrd_max==None or i>thrd_max:
            thrd_max=i

if thrd_max==None:
    print(-1)
else:
    print(thrd_max)
