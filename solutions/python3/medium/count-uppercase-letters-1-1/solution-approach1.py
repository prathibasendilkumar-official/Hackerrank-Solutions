# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-uppercase-letters-1-1/problem?isFullScreen=true
# Problem     Count Uppercase Letters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:33 p.m.
# Technique   linear-scan-character-comparison
# Time        O(N)
# Space       O(1)
# Insight     The algorithm iterates through the string once, incrementing a counter whenever a character falls within the ASCII range of 'A' to 'Z'.
# Interview   Before: "I could use a regex to find uppercase letters." After: "A linear scan is more efficient here, achieving O(N) time complexity by checking each character's ASCII value directly, which handles the 1000-character constraint optimally."
# Pitfalls    (1) Failing to account for non-alphabetic characters like digits or punctuation which are explicitly ignored by the range check.  (2) Assuming the input string might be empty, though the constraints specify a minimum length of 1.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
count=0
for i in range(len(s)):
    if 'A'<=s[i]<='Z':
        count=count+1
print(count)
