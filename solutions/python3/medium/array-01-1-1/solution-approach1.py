# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 12:21 p.m.
# Technique   linear-scan-parity-counting
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input list once to populate an array and a second time to increment parity counters based on the modulo operator.
# Interview   Before: "How would you count parity in a stream?" After: "I would use a linear scan with O(n) time and O(n) space to store the elements, checking each integer with the modulo operator to increment separate odd and even counters."
# Pitfalls    (1) The code assumes each element is provided on a new line, which may fail if the input format provides the array elements on a single line.  (2) The use of input() inside a loop for n elements is inefficient for large inputs compared to reading from sys.stdin.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=[]
odd=0
even=0
for i in range(n):
    l.append(int(input()))
for i in l:
    if i%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd}")
print(f"Even: {even}")
