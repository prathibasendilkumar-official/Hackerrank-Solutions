# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/smarty-affix/problem?isFullScreen=true
# Problem     Smarty Affix
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 01:36 p.m.
# Technique   formatted-string-padding
# Time        O((n-m) * log10(n))
# Space       O(log10(n))
# Insight     The code uses Python's f-string formatting to dynamically pad each integer in the range [m, n] with leading zeros based on the total number of digits in the upper bound n.
# Interview   Before: "I would iterate through the range and manually calculate the number of zeros to prepend." After: "I used f-string formatting with dynamic width, which is O((n-m) * log10(n)) time, ensuring consistent padding relative to the maximum value n."
# Pitfalls    (1) Using a fixed padding width instead of len(str(n)) fails to match the requirement for dynamic zero-affixing based on the range.  (2) Failing to include n+1 in the range function results in missing the upper bound value in the output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
m = int(input())
n = int(input())
for i in range(m, n+1):
    print(f"{i:0{len(str(n))}d}", end=" ")
