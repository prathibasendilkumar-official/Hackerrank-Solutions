# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/stock-span-12/problem?isFullScreen=true
# Problem     Stock span 12
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:30 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
l = []
for i in range(n):
    x = int(input())
    l.append(x)

lst = []
for i in range(n):
    span = 1
    j = i - 1
    while j >= 0 and l[j] <= l[i]:
        span += 1
        j -= 1
    lst.append(span)

for s in lst:
    print(s)
