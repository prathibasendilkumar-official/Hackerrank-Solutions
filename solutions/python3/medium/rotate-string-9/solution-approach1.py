# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-string-9/problem?isFullScreen=true
# Problem     Rotate String 9
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:48 p.m.
# Technique   string-rotation-simulation
# Time        O(N^2)
# Space       O(N)
# Insight     The algorithm verifies if the goal string exists as a cyclic shift by iteratively rotating the input string and comparing it to the target.
# Interview   Before: "I would use a sliding window or string concatenation to check for rotations." After: "I implemented a simulation that performs N rotations, each taking O(N) for comparison, resulting in O(N^2) time complexity, which is efficient for the given constraint of N=100."
# Pitfalls    (1) Failing to check if the lengths of s and goal are equal before starting the rotation loop.  (2) Assuming the strings are identical without performing the full N rotations.  (3) Neglecting to handle empty strings if the constraints allowed them, though the current logic handles equal empty strings correctly.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input().strip()
goal = input().strip()
can_rotate = False

if len(s) == len(goal):
  for _ in range(len(s)):
    if s == goal:
      can_rotate = True
      break
    s = s[1:] + s[0]
print(str(can_rotate).lower())
