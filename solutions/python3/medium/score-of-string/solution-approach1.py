# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/score-of-string/problem?isFullScreen=true
# Problem     Score of String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:17 p.m.
# Technique   linear-scan-adjacent-difference
# Time        O(n)
# Space       O(1)
# Insight     The algorithm iterates through the string once, calculating the absolute difference between consecutive ASCII values and accumulating them into a running total.
# Interview   Before: "I would use a nested loop to compare every character pair." After: "That would be O(n^2). Instead, a single linear pass over the string with O(n) time and O(1) space is sufficient, as we only need to compare adjacent characters at index i and i+1."
# Pitfalls    (1) Using range(len(str1)) instead of range(len(str1)-1) causes an IndexError when accessing the i+1 index.  (2) Failing to handle the minimum string length constraint of 2, though the loop range correctly handles it by skipping execution for length 1.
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
