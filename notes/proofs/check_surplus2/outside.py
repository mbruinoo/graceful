"""Lead: pairs "word node" for all words of n nodes without 0 0 0 that are OUTSIDE the class (surplus 3 or more both ways), up to mirroring. Input for bin/base n budget tries FILE."""
import sys
n=int(sys.argv[1])
def cls(w):
    for o in (0,1):
        c=m=0
        for i in range(1,len(w)-1):
            if w[i]=='0': c=max(0,c+(1 if i%2==o else -1)); m=max(m,c)
        if m<=2: return True
    return False
def go(w,left):
    if left==0: yield w; return
    if not w.endswith('00'): yield from go(w+'0',left-1)
    if left>1: yield from go(w+'1',left-2)
k=0
for w in go('',n):
    if w<=w[::-1] and not cls(w):
        k+=1
        for v in range(n): print(w,v)
print(k,'words',file=sys.stderr)
