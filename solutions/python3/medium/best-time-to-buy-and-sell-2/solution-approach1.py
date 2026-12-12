# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/best-time-to-buy-and-sell-2/problem?isFullScreen=true
# Problem     Best Time To Buy And Sell 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 12:02 p.m.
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
