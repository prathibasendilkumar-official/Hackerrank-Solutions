# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/unpredictable-rhythms/problem?isFullScreen=true
# Problem     Unpredictable Rhythms
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 01:56 p.m.
# ──────────────────────────────────────────────────

a=int(input())
b=int(input())

if a <= 0 or b <= 0 or a >= b:
    print("Provide valid input")
else:
    for i in range(a, b + 1):
        count = 0
        j = 1

        while j <= i:
            if i % j == 0:
                count += 1
            j += 1

        if count == 2:
            print(i, end=" ")
