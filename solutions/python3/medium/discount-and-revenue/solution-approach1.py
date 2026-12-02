# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/discount-and-revenue/problem?isFullScreen=true
# Problem     Discount and Revenue
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:31 p.m.
# Technique   conditional-revenue-calculation
# Time        O(1)
# Space       O(1)
# Insight     The program calculates total revenue and applies a conditional ten percent discount only when the revenue exceeds five thousand, formatting the output to two decimal places for values above the threshold.
# Interview   Before: "How do you handle the conditional discount logic?" After: "I calculate the revenue first, then apply a 10% discount if it exceeds 5000, ensuring O(1) time complexity. I must handle the specific output formatting requirements for both the discount and net revenue cases."
# Pitfalls    (1) The code fails to format the discount as a float with two decimal places when the revenue is 5000 or less, contradicting the sample output format.  (2) The condition 'rev > 5000' strictly excludes 5000, which might be misinterpreted if the requirement implied 'at least 5000'.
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
    
    
