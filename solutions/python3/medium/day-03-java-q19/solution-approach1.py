# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q19/problem?isFullScreen=true
# Problem     Converting Number to String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:12 p.m.
# Technique   array-lookup-mapping
# Time        O(1)
# Space       O(1)
# Insight     The program maps an integer input to its corresponding English word using a fixed-size list index, provided the input falls within the inclusive range of zero to nine.
# Interview   Before: "How would you convert a single-digit integer to its word representation?" After: "I used an array lookup for O(1) time and space complexity, ensuring the input is validated against the constraint 0 <= N <= 9 to handle invalid inputs correctly."
# Pitfalls    (1) Failing to handle the invalid input case where N is greater than nine as specified in the constraints.  (2) Assuming the input range includes negative numbers when the problem statement explicitly defines N as greater than or equal to zero.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
words=['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine']
if n>9:
    print("Invalid Input")
else:
    print(f"Integer is {n} and String is {words[n]}")
