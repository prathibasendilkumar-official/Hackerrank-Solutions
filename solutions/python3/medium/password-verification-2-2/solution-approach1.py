# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/password-verification-2-2/problem?isFullScreen=true
# Problem     Password verification 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:33 p.m.
# Technique   linear-scan-validation
# Time        O(n)
# Space       O(1)
# Insight     The algorithm iterates through the string to verify character constraints while simultaneously checking length and starting character conditions to determine password validity.
# Interview   Before: I would check each condition using multiple regex patterns. After: I can perform a single O(n) pass to validate the length, starting character, and forbidden characters, though this specific implementation misses the required digit and capital letter checks.
# Pitfalls    (1) The code fails to verify the presence of at least one numeric digit as required by the problem statement.  (2) The code fails to verify the presence of at least one capital letter as required by the problem statement.  (3) The condition i=='' is logically unreachable in Python for a string iteration, failing to detect space characters correctly.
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
