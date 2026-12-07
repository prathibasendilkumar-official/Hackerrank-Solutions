# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/score-of-string/problem?isFullScreen=true
# Problem     Score of String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:17 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str1=input()
val=0
value=0
for i in range(len(str1)-1):
    a=ord(str1[i])
    b=ord(str1[i+1])
    val=abs(a-b)
    value=val+value
print(value)
