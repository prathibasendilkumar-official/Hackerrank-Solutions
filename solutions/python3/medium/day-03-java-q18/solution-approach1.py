# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q18/problem?isFullScreen=true
# Problem     Greatest of Three Numbers
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:03 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    print(f"Number1 is maximum with value of {a:.1f}")
elif b>a and b>c:
    print(f"Number2 is maximum with value of {b:.1f}")
else:
    print(f"Number3 is maximum with value of {c:.1f}")
