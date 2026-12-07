# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/replace-all-digits-with-characters-1/problem?isFullScreen=true
# Problem     Replace All Digits with Characters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:09 p.m.
# Technique   string-builder-iteration
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the string, appending characters directly if they are letters or calculating the shifted character using the previous index if the current character is a digit.
# Interview   Before: "How would you replace digits with shifted characters in a string?" After: "I iterate through the string in O(n) time, using the previous character and the current digit to compute the new character via ASCII offsets, ensuring the result stays within the lowercase English alphabet as guaranteed."
# Pitfalls    (1) Accessing s[i-1] when i is 0 would cause an IndexError, though the problem constraints guarantee digits only appear at odd indices.  (2) Using string concatenation in a loop creates a new string object in each iteration, which is inefficient for very large inputs.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input()
res = ""
for i in range(len(s)):
    if s[i].isdigit():
        ch = chr(ord(s[i-1]) + int(s[i]))
        res += ch
    else:
        res += s[i]

print(res)
