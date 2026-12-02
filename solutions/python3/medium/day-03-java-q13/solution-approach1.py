# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q13/problem?isFullScreen=true
# Problem     Sum of Digits
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 12:24 p.m.
# ──────────────────────────────────────────────────

n=input()
if len(n)==2:
    print(f"Sum of Digit {n} is {(int(n[0])+int(n[1])):03d}")  
else:
    print("Invalid Input")
