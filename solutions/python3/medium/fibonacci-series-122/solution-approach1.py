# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/fibonacci-series-122/problem?isFullScreen=true
# Problem     Fibonacci series
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 03:01 p.m.
# Technique   precomputed-list-summation
# Time        O(1)
# Space       O(1)
# Insight     The implementation precomputes the first twenty Fibonacci numbers into a list and sums the elements within the inclusive range defined by the input indices.
# Interview   Before: "How would you sum Fibonacci numbers in a range?" After: "I precompute the sequence up to the constraint limit of 20 in O(1) time and space, then iterate through the specified range to calculate the sum, ensuring I handle the 'Invalid Input' constraint check first."
# Pitfalls    (1) The code uses a hardcoded range of 20, which fails if the input constraints are updated to a larger value.  (2) The range check incorrectly uses n > 20 for the m variable, potentially allowing invalid m values.  (3) The indexing l[i-1] assumes the Fibonacci sequence starts at index 1, which may conflict with standard zero-based indexing definitions.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
m=int(input())
s=0
if n<1 or n>20 or m<1 or n>20:
    print("Invalid Input")
else:
    a=0
    b=1
    l=[0,1]
    for i in range(2,21): 
        c=b+a
        l.append(c)
        a=b
        b=c        
    for i in range(n,m+1):
        s=s+l[i-1]
    
    print(f"The Sum of Fibonacci value is {s:.1f}")
        
        
        
