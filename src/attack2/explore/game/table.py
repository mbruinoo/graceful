# Build the G(n) table from counts.txt (output of gamesparse). Usage: python3 table.py
import re
from math import comb, factorial
T={7:164,8:752,9:4020,10:23576,11:155632,12:1112032,13:8733628,14:73547332}  # tree placements, README section 4
def formula(n):
    I=n-2; f=0
    for j in range(I+1):
        k=I-j
        f+= comb(2*(j+1),j+1)//(j+2) if j<=k else (comb(n-1,k)-(comb(n-1,k-1) if k>=1 else 0))
    return f
prev=pprev=None
print("| n | G(n) | G(n)/G(n-1) | change in ratio | G(n)^(1/(n-2)) | reachable states | = formula | dead-end states | P(random play hits dead end) | G/tree placements |")
print("|---|---|---|---|---|---|---|---|---|---|")
for l in open('counts.txt'):
    d=dict(re.findall(r'([\w()]+)=(\S+)',l)); n=int(d['n']); G=int(d['G'])
    r=G/prev if prev else None; rd=(r-prev/pprev) if pprev else None
    R=int(d['reachable_states']); assert int(d['live_states'])+int(d['deadend_states'])==R
    print(f"| {n} | {G:,} | {r and f'{r:.3f}' or ''} | {rd and f'{rd:+.3f}' or ''} | {G**(1/(n-2)):.3f} | {R:,} | {'yes' if formula(n)==R else 'NO'} | {d['deadend_states']} | {float(d['P(random_play_dead_end)']):.2e} | {f'{G/T[n]:.3f}' if n in T else ''} |")
    pprev,prev=prev,G
