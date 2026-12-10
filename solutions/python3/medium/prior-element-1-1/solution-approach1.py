# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/prior-element-1-1/problem?isFullScreen=true
# Problem     Prior Element 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:20 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
lst = list(map(int, input().split()))

if n == 0:
    print(0)
else:
    count = 1
    maxx = lst[0]

    for i in range(1, n):
        if lst[i] > maxx:
            count += 1
            maxx = lst[i]

    print(count)
