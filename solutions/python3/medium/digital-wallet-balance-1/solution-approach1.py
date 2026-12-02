# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/digital-wallet-balance-1/problem?isFullScreen=true
# Problem     Digital Wallet Balance 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 10:29 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
ini,trans1,trans2,trans3=map(int,input().split())
tot=trans1+trans2+trans3
rem=ini-tot
print(f"Total Transactions: {tot}\nRemaining Balance: {rem}")
