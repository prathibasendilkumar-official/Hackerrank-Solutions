# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q20/problem?isFullScreen=true
# Problem     Eligible for Placement
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:20 p.m.
# Technique   conditional-logic-branching
# Time        O(1)
# Space       O(1)
# Insight     The student is deemed eligible if they satisfy either the single-arrear condition with a CGPA above 70 or the one-to-two-arrear condition with a CGPA above 75.
# Interview   Before: "How would you evaluate eligibility based on multiple overlapping criteria?" After: "I use conditional branching to check the specific arrear and CGPA thresholds, ensuring O(1) time complexity while correctly handling the distinct requirements for 1 or 2 arrears."
# Pitfalls    (1) Confusing the strict inequality requirement for CGPA with inclusive bounds.  (2) Failing to account for the specific logic where 1 arrear is covered by two different CGPA thresholds.  (3) Incorrectly grouping the logical OR condition for arrears, which could lead to logic errors for students with 2 arrears.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
name=input()
arr=int(input())
cg=int(input())
print(f"Name of the Student:{name}")
if arr==1 and cg>70:
    print(f"{name} is Eligible for Placement")
elif (arr==1 or arr==2) and cg>75:
    print(f"{name} is Eligible for Placement")
else:
    print(f"{name} is Not Eligible for Placement")
    
