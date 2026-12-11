# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/cruise-1/problem?isFullScreen=true
# Problem     Cruise 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 11:04 p.m.
# Technique   linear-scan-running-sum
# Time        O(T)
# Space       O(T)
# Insight     The algorithm maintains a running total of guests by adding entries and subtracting exits at each hour, updating the global maximum whenever the current count exceeds the previous peak.
# Interview   Before: "How would you track the peak occupancy of a cruise ship given hourly entry and exit logs?" After: "I iterate through the arrays once, updating the current guest count in O(T) time and O(T) space, ensuring the maximum is captured at each hourly interval."
# Pitfalls    (1) Failing to account for the specific output format string required by the problem statement.  (2) Assuming the input arrays E and L are always provided on a single line when the problem description implies potential newline separation.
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
