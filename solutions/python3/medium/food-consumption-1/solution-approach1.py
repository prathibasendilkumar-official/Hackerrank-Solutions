# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/food-consumption-1/problem?isFullScreen=true
# Problem     Food Consumption 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:40 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
r=int(input())
unit=int(input())
n=int(input())
l=list(map(int,input().split()))
prd=r*unit
count=0
sums=0
for i in range(n):
    sums+=l[i]
    count+=1
    if sums>=prd:
        break
if sums>=prd:
    print(f"Amount of food in 1st {count} houses is sufficient for all the rats")
else:
    print(0)
