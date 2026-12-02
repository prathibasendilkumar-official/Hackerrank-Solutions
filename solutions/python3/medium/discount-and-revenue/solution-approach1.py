# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/discount-and-revenue/problem?isFullScreen=true
# Problem     Discount and Revenue
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:31 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
price=int(input())
quant=int(input())
rev=price*quant
if rev>5000:
    dis=(rev*10)/100
    net_rev=rev-dis
    print(f"The discount is Rs.{dis:.2f}")
    print(f"The net revenue is Rs.{net_rev:.2f}")
else:
    dis=0
    print(f"The discount is Rs.{dis}")
    print(f"The net revenue is Rs.{rev:.2f}")
    
    
