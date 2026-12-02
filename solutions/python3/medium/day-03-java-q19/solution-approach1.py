# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q19/problem?isFullScreen=true
# Problem     Converting Number to String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:12 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
words=['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine']
if n>9:
    print("Invalid Input")
else:
    print(f"Integer is {n} and String is {words[n]}")
