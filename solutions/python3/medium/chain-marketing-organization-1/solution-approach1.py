# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:47 p.m.
# Technique   conditional-string-parsing
# Time        O(N)
# Space       O(N)
# Insight     The program calculates commissions based on the number of child members, applying a 10% rate per child for the parent and a flat 5% rate for each child or a lone parent.
# Interview   Before: "How do you calculate the commission for a multi-level marketing structure?" After: "The logic uses a conditional branch to handle the parent's commission based on the child count, resulting in O(N) time complexity where N is the number of children."
# Pitfalls    (1) The output format for total members and commission details changes capitalization between the 'Y' and 'N' branches, which may cause formatting errors.  (2) The code assumes comma-separated input for children, which fails if the input contains extra spaces or different delimiters.  (3) The commission calculation uses integer division, which is correct for the given fixed amount but may lose precision if the scheme amount changes.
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
