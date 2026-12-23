import sys
# count words (letters 0:1 node,1:2 nodes), no 000, no 1111, every stretch surplus in [-B,B]
from collections import Counter
for B in (1,2):
    # state: last run (letter,len), parity, maxsuffix range: prefix s, min prefix, max prefix relative
    cur={0:Counter({(None,0,0,0,0):1})}
    tot=[]
    for n in range(0,54):
        c=cur.get(n,Counter()); tot.append(sum(c.values()))
        for (l,r,par,lo,hi),m in c.items():  # lo=min(prefix)-prefix, hi=max-prefix
            for b in(0,1):
                rr=r+1 if b==l else 1
                if (b==0 and rr>2) or (b==1 and rr>3): continue
                if b==0:
                    st=1 if par==0 else -1; L=min(0,lo-st);H=max(0,hi-st)
                else: L,H=lo,hi
                if H-L>B: continue
                cur.setdefault(n+1+b,Counter())[(b,rr,1-par,L,H)]+=m
    print(B,[(n,tot[n]) for n in range(8,54)])
