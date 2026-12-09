# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/queue-38/problem?isFullScreen=true
# Problem     Queue 38
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:27 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
load=int(input())
lst=list(map(int,input().split()))
sums=0
for i in lst:
    sums=sums+i
bus=sums/load
print(f"{math.ceil(bus)}")
