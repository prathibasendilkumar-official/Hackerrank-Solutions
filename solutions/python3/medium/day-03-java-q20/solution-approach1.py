# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q20/problem?isFullScreen=true
# Problem     Eligible for Placement
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:20 p.m.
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
    
