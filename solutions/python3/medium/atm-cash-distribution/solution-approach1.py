# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/atm-cash-distribution/problem?isFullScreen=true
# Problem     ATM Cash Distribution
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 10:56 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
amount = int(input())

n500 = amount // 500
amount = amount % 500

n200 = amount // 200
amount = amount % 200

n50 = amount // 50

print("500 Notes:", n500)
print("200 Notes:", n200)
print("50 Notes:", n50)
