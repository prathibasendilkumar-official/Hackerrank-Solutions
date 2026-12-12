# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/divisor-game-2-2/problem?isFullScreen=true
# Problem     Divisor Game 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-12, 11:38 a.m.
# Technique   parity-check-game-theory
# Time        O(1)
# Space       O(1)
# Insight     The game is equivalent to a parity check because an even number allows a player to always move to an odd number, while an odd number forces a player to move to an even number.
# Interview   Before: "I should simulate the game using recursion or dynamic programming to track all possible moves." After: "Since the game state depends only on parity, I can solve it in O(1) time by checking if n is even, which is the winning condition for Alice."
# Pitfalls    (1) Assuming the game requires simulation when the parity-based winning condition is sufficient.  (2) Misinterpreting the game rules by failing to recognize that any move from an odd number results in an even number.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

if n % 2 == 0:
    print("true")
else:
    print("false")
        
    
