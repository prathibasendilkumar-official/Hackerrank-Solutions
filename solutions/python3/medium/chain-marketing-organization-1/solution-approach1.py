# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:47 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT
parent = input().strip()
choice = input().strip()

amount = 5000

if choice == 'Y':
    children = input().split(',')
    
    count = len(children) + 1
    parent_commission = len(children) * (amount * 10 // 100)
    
    print(f"TOTAL MEMBERS:{count}")
    print("COMISSION DETAILS")
    print(parent + ":", parent_commission, "INR")
    
    for name in children:
        print(name.strip() + ":", amount * 5 // 100, "INR")

else:
    print("Total Members: 1")
    print("Comission Details")
    print(parent + ":", amount * 5 // 100, "INR")
