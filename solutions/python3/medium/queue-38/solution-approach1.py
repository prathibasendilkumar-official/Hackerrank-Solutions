# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/queue-38/problem?isFullScreen=true
# Problem     Queue 38
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:27 p.m.
# Technique   mathematical-summation-ceiling
# Time        O(n)
# Space       O(n)
# Insight     The total number of buses required is the ceiling of the total number of people divided by the bus capacity, because groups are processed sequentially and the queue order is preserved.
# Interview   Before: "I should simulate the bus filling process group by group." After: "Since groups are processed in order and the bus capacity is constant, the total buses needed is simply ceil(sum(groups) / capacity), which runs in O(n) time and handles the constraint where each group size is at most m."
# Pitfalls    (1) Assuming the simulation requires explicit queue management when the total sum divided by capacity is sufficient.  (2) Failing to use ceiling division, which results in undercounting buses when the total number of people is not perfectly divisible by the bus capacity.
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
