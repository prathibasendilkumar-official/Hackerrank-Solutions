# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/palindrome-check-99-1/problem?isFullScreen=true
# Problem     Palindrome Check 99
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:31 p.m.
# Technique   string-slicing-reversal
# Time        O(N)
# Space       O(N)
# Insight     The program determines if a string is a palindrome by comparing the original input to its reversed version using Python's slicing syntax.
# Interview   Before: "I would iterate through the string with two pointers to check for equality." After: "Using Python's slicing operator s[::-1] is more idiomatic and concise, achieving O(N) time and O(N) space complexity while correctly handling the case-sensitive requirement for strings up to 1000 characters."
# Pitfalls    (1) Failing to account for case-sensitivity, as the problem explicitly requires a case-sensitive comparison.  (2) Assuming the input might contain non-alphabetic characters, though the constraints specify only English alphabets.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
if s==s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
