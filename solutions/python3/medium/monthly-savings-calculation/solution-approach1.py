# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/monthly-savings-calculation/problem?isFullScreen=true
# Problem     Monthly Savings Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 10:26 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
sal,rent,food,trans=map(int,input().split())
expen=rent+food+trans
saving=sal-expen
print(f"Total Expenses: {expen}")
print(f"Monthly Savings: {saving}")
print(f"Annual Savings: {saving*12}")
