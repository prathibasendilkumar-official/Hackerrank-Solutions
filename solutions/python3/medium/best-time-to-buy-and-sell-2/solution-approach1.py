# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/best-time-to-buy-and-sell-2/problem?isFullScreen=true
# Problem     Best Time To Buy And Sell 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:02 p.m.
# Technique   nested-loop-brute-force
# Time        O(n^2)
# Space       O(n)
# Insight     The algorithm iterates through every possible pair of buy and sell days to identify the maximum difference where the sell day occurs after the buy day.
# Interview   Before: "I could use a nested loop to check every pair." After: "This O(n^2) approach is simple but inefficient for large inputs; a single-pass O(n) approach tracking the minimum price seen so far would be better."
# Pitfalls    (1) The O(n^2) time complexity will exceed time limits for large input arrays.  (2) The nested loop structure incorrectly assumes that checking every pair is necessary to find the maximum profit.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
profit=0
for i in range(n):
    for j in range(i+1,n):
        if l[j]-l[i]>profit:
            profit=l[j]-l[i]
print(f"{profit}")
