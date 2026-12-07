# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/password-verification-2-2/problem?isFullScreen=true
# Problem     Password verification 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:33 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDO
pas=input()
for i in pas:
    if '0'<= pas[0]<= '9' or len(pas)<4 or i=='' or i=='/':
        v=0
        break
    else:
        v=1
if v==1:
    print("Your Password is Valid")
else:
    print("Your Password is Invalid")
