# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-string-9/problem?isFullScreen=true
# Problem     Rotate String 9
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:48 p.m.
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
