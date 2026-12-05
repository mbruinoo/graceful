# Finer opening table (mirror folded: keep the representative with centre@0, hub@0 & mid@m, or hub@0 & leaf@m).
import collections
from classify import parse
from analyze import who
def topblock(c,st,m,x0):
    # number of leaves of the hub at x0 on the top labels m, m-1, ... (contiguous)
    for mid,hub,lv in st:
        if hub==x0:
            k=0
            while m-k in lv: k+=1
            return k,mid,hub
for M in range(1,11):
    m=3*M+6; sols=[parse(l) for l in open(f'sol{M}.txt')]
    rows=collections.Counter()
    for c,st in sols:
        a,b=who(c,st,0),who(c,st,m)
        if (a,b)==('centre','mid'):
            mids=sorted(x for x,_,_ in st)
            rows[('centre@0, mid@m', f'other mids at m-{m-mids[1]}, m-{m-mids[0]}' if mids[0]>m-5 else 'a mid below m-4')]+=1
        elif (a,b)==('hub','mid'):
            rows[('hub@0, its mid@m', f'centre at {c if c<5 else ("m-%d"%(m-c) if c>m-5 else "middle")}')]+=1
        elif (a,b)==('hub','leaf'):
            k,mid,_=topblock(c,st,m,0)
            nat = k==M
            rows[('hub@0, leaf@m', f'{k}/{M} of its leaves on top, centre at {c if c<5 else ("m-%d"%(m-c) if c>m-5 else "middle")}')]+=1
    print(f'M={M}')
    for k,v in sorted(rows.items()): print(f'   {k[0]:18s} {k[1]:45s} {v}')
