# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/theater-discount/problem?isFullScreen=true
# Problem     Theater Discount
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 10:38 p.m.
# ──────────────────────────────────────────────────

tic=int(input())
ref=input()
cou=input()
typ=input()

if tic<5 or tic>40:
    print("Minimum of 5 and Maximum of 40 tickets")

elif typ!='k' and typ!='q':
    print("Invalid Input")

else:
    if typ=='k':
        cost=tic*75
    else:
        cost=tic*150

    if tic>20:
        cost=cost-(cost*10/100)

    if cou=='y':
        cost=cost-(cost*2/100)

    if ref=='y':
        cost=cost+(tic*50)

    print(f"Ticket cost:{cost:.2f}")
