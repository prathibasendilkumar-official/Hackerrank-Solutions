# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-01/challenges/day-02-java-q4/problem?isFullScreen=true
# Problem     Decimal Formatting-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:35 p.m.
# ──────────────────────────────────────────────────

from decimal import Decimal, ROUND_HALF_UP

n = Decimal(input())

for i in [5, 4, 3, 2, 1]:
    value = n.quantize(Decimal('1.' + '0' * i), rounding=ROUND_HALF_UP)
    print(value)

print(int(n))
