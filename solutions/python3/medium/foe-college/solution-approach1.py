# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/foe-college/problem?isFullScreen=true
# Problem     FOE college
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-06, 12:45 a.m.
# Technique   conditional-max-comparison
# Time        O(1)
# Space       O(1)
# Insight     The code validates inputs for negativity, checks for equality across all departments, and then identifies all departments matching the maximum placement count using independent conditional checks.
# Pitfalls    (1) Failing to handle negative inputs as 'Input is Invalid' before performing calculations.  (2) Using an if-elif structure instead of independent if-statements, which would prevent printing multiple departments when they share the same maximum value.  (3) Neglecting the specific requirement to print 'None of the department has got the highest placement' when all three inputs are equal.
# ──────────────────────────────────────────────────

cse = int(input())
ece = int(input())
mech = int(input())

if cse < 0 or ece < 0 or mech < 0:
    print("Input is Invalid")

elif cse == ece == mech:
    print("None of the department has got the highest placement")

else:
    maximum = max(cse, ece, mech)

    print("Highest Placement:")

    if cse == maximum:
        print("CSE")

    if ece == maximum:
        print("ECE")

    if mech == maximum:
        print("MECH")
    
