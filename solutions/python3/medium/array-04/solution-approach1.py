# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:50 p.m.
# Technique   linear-scan-max-filter
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the list once, maintaining the maximum value among all integers that satisfy the double-digit constraint.
# Interview   Before: "How do you find the largest two-digit number in an array?" After: "I iterate through the array in O(n) time, updating a maximum variable only when an element is between 10 and 99 inclusive, handling the case where no such number exists."
# Pitfalls    (1) Failing to handle the case where no double-digit integers exist, which requires printing the specific string Roses are not Found.  (2) Incorrectly identifying double-digit integers by using an improper range, such as failing to exclude single-digit or triple-digit numbers.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
l=list(map(int,input().split()))
ma=0
for i in l:
    if 9<i<100:
        if i>ma:
            ma=i
if ma>0:
    print(f"The rose he chose from the box is {ma}")  
else:
    print("Roses are not Found")
