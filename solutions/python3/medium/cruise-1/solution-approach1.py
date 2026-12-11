# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/cruise-1/problem?isFullScreen=true
# Problem     Cruise 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 11:04 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
t = int(input())

e = list(map(int, input().split()))
l = list(map(int, input().split()))

guests = 0
maximum = 0

for i in range(t):
    guests = guests + e[i] - l[i]

    if guests > maximum:
        maximum = guests

print("Maximum number of guests within", t, "hours is", maximum)
