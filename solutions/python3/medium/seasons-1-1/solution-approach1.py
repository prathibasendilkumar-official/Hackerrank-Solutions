# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/seasons-1-1/problem?isFullScreen=true
# Problem     Seasons 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 02:31 p.m.
# Technique   conditional-range-mapping
# Time        O(1)
# Space       O(1)
# Insight     The program maps an integer month to a specific season string using nested conditional ranges, while explicitly validating the input against the 1–12 range constraint.
# Interview   Before: "I would use a dictionary to map months to seasons." After: "Using conditional ranges is O(1) and handles the 1–12 range constraint efficiently, ensuring that any input outside this range correctly triggers the 'Invalid month' output."
# Pitfalls    (1) Failing to handle the input string format 'Enter the month:X' by incorrectly parsing the integer.  (2) Incorrectly mapping the winter season, which spans across the year boundary (December, January, February).  (3) Neglecting the 'Invalid month' requirement for inputs outside the 1–12 range.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input()
month = int(s.split(":")[-1])
if month >= 1 and month <= 12:
    if month >= 3 and month <= 5:
        print("Season:Spring")
    elif month >= 6 and month <= 8:
        print("Season:Summer")
    elif month >= 9 and month <= 11:
        print("Season:Autumn")
    else:
        print("Season:Winter")
else:
    print("Invalid month")
