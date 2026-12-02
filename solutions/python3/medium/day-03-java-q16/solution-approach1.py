# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/day-03-java-q16/problem?isFullScreen=true
# Problem     Vowels or Consonants
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 03:35 p.m.
# Technique   conditional-character-classification
# Time        O(1)
# Space       O(1)
# Insight     The code classifies a single character by checking membership in a hardcoded set of vowels, identifying digits as invalid, and defaulting all other characters to consonants.
# Interview   Before: "How would you handle non-alphabetic input?" After: "I check if the character is a digit to print 'Invalid Input' in O(1) time, ensuring the logic correctly distinguishes vowels from consonants for any single character input."
# Pitfalls    (1) The code incorrectly classifies non-alphabetic symbols like punctuation as consonants because it only explicitly excludes digits.  (2) The logic assumes the input is always a single character, which may fail if the input string contains multiple characters.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
ch=input()
if ch=='a'or ch=='e'or ch=='i'or ch=='o'or ch=='u' or ch=='A'or ch=='E'or ch=='I'or ch=='O'or ch=='U':
    print(f"The Character {ch} is Vowel")
elif ch>='0' and ch<='9':
    print(f"Invalid Input")
else:
    print(f"The Character {ch} is Consonant")
