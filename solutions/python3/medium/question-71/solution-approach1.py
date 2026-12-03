# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/question-71/problem?isFullScreen=true
# Problem     Fuel Consumption
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:46 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())

if a <= 0 or b <= 0:
    print("Invalid Input")
else:
    liters = (a / b) * 100
    miles = b * 0.6214
    gallons = a * 0.2642
    mpg = miles / gallons

    print(f"Liters/100KM ")
    print(f"{liters:.2f}")
    print(f"Miles/gallons ")
    print(f"{mpg:.2f}")
