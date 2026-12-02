# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q16/problem?isFullScreen=true
# Problem     Vowels or Consonants
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:35 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
ch=input()
if ch=='a'or ch=='e'or ch=='i'or ch=='o'or ch=='u' or ch=='A'or ch=='E'or ch=='I'or ch=='O'or ch=='U':
    print(f"The Character {ch} is Vowel")
elif ch>='0' and ch<='9':
    print(f"Invalid Input")
else:
    print(f"The Character {ch} is Consonant")
