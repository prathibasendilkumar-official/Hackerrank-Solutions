# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/odd-or-even-4-6/problem?isFullScreen=true
# Problem     ODD OR EVEN NUMBER
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:26 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n>0 and n<=100:
    if n%2==0:
        print(f"The Given Number {n:03} is Even.")
    else:
        print(f"The Given Number {n:03d} is Odd.")
else:
    print("Invalid Input")
