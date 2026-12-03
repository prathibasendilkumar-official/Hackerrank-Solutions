# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/neon-number-9-2/problem?isFullScreen=true
# Problem     NEON-NUMBER
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 12:12 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
if n < 1 or n > 9:
    print("Invalid Input")
else:
    square = n * n
    sum = 0

    while square > 0:
        digit = square % 10
        sum = sum + digit
        square = square // 10

    if sum == n:
        print(f"{n:03d} is a Neon Number.")
    else:
        print(f"{n:04d} is not a Neon Number.")
