import sys,collections
bad=collections.Counter(); tot=collections.Counter()
for f in sys.argv[1:]:
    for l in open(f):
        r,rest=l.split('\t'); x=list(map(int,rest.split()))[1:]
        A=tuple(sorted(set(v for v in x if v>0))); B=tuple(sorted(set(-v for v in x if v<0)))
        key=(A,B) if A<=B else (B,A)
        tot[key]+=1
        if r.startswith('NO'): bad[key]+=1
def gaps(S): return max(b-a for a,b in zip((0,)+S,S))
good=[k for k in tot if bad[k]==0]
# among always-good pairs, which are not covered by H (one side interval, other gaps<=2)?
def H(k):
    A,B=k
    return (gaps(A)==1 and gaps(B)<=2) or (gaps(B)==1 and gaps(A)<=2)
nh=[k for k in good if not H(k)]
print('pairs',len(tot),'good',len(good),'good not H',len(nh))
for k in sorted(nh,key=lambda k:-tot[k])[:40]: print(k,tot[k])
print('H pairs with failures:',[k for k in tot if H(k) and bad[k]])
