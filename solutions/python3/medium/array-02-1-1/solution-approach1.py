# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:36 p.m.
# Technique   slicing-reverse-iteration
# Time        O(n)
# Space       O(n)
# Insight     The program reads n integers into a list and utilizes Python's slicing syntax to iterate through the elements in reverse order.
# Interview   Before: "How would you reverse an array?" After: "I would use slicing or a two-pointer swap. This implementation uses O(n) time and O(n) space to store the input, then prints the reversed sequence as required by the problem format."
# Pitfalls    (1) The input format requires reading n integers individually, which fails if the input provides all integers on a single line.  (2) The output format requires printing each element on a new line, which may conflict with expectations of space-separated output.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
for i in range(n):
    l.append(int(input()))
print("Reversed array is:")
for i in l[::-1]:
    print(i)
