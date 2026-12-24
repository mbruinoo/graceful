# listed.py BAD K LO HI : the listed words of K to 30 nodes, both directions, once for each size LO to HI, as input "p m" for cuts with SAMPLE -2 (all words that begin with p)
import sys
b,k,lo,hi=sys.argv[1],*map(int,sys.argv[2:5]); W=set()
for l in open(b):
    w=l.split()[0]; n=len(w)+w.count('1')
    if k<=n<=30: W|={w,w[::-1]}
W={w for w in W if not any(w[:i] in W for i in range(1,len(w)))}
for n in range(lo,hi+1):
    for w in sorted(W): print(w,n)
