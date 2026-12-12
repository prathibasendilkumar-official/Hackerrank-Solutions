# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/next-smallest/problem?isFullScreen=true
# Problem     Next Smallest
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:00 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))
new = []
for i in range(n):
    res = -1
    for j in range(i + 1, n):
        if lst[j] < lst[i]:
            res = lst[j]
            break
    new.append(str(res))

for val in new:
    print(val, end=" ")
