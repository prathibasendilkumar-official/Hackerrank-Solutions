# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/employee-username-validation/problem?isFullScreen=true
# Problem     Employee Username Validation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:19 p.m.
# Technique   split-length-check
# Time        O(N)
# Space       O(N)
# Insight     The code determines validity by checking if the input string contains any whitespace, as the split method partitions the string into a list based on whitespace characters.
# Interview   Before: "How would you validate a username for spaces?" After: "I would use the split method to check if the resulting list has exactly one element, which runs in O(N) time and O(N) space, ensuring no spaces exist in the input string."
# Pitfalls    (1) Using split without arguments treats any whitespace sequence as a delimiter, which correctly identifies invalid usernames but might behave unexpectedly if the input contains leading or trailing spaces.  (2) The logic assumes that a valid username must not contain any whitespace, failing to account for potential requirements regarding minimum or maximum length constraints.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
str1=input().split()
if len(str1)==1:
    print("Valid Username")
else:
    print("Invalid Username")
