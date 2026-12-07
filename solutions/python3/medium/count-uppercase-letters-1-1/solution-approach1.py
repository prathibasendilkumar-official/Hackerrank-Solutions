# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-uppercase-letters-1-1/problem?isFullScreen=true
# Problem     Count Uppercase Letters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:33 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
count=0
for i in range(len(s)):
    if 'A'<=s[i]<='Z':
        count=count+1
print(count)
