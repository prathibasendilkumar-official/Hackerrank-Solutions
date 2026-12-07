# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/difference-of-the-character/problem?isFullScreen=true
# Problem     Difference of the character
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:02 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str1=input()
star=0
hashs=0
for i in range(len(str1)):
    if str1[i]=='*':
        star=star+1
    else:
        hashs=hashs+1
diff=abs(star-hashs)
if diff%2==0:
    print(f"The Difference of the character in the given string: {diff:02d}")
else:
    print(f"The Difference of the character in the given string: {diff:03d}")
    
    
