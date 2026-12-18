# As twoblock.py, but each new leg's labels must be ONE block, or one block of L-1 plus one stray label.
# Legs in increasing order first; if that fails, every order is tried.   python3 blockstray.py K N
import sys
from itertools import permutations
src=open('twoblock.py').read()
a=sys.argv[1:]; sys.argv=['x',a[0],a[1],'2']
pre,post=src.split('def parts'); pre=pre.replace("if runs(ns)>B: continue","if not shape(ns): continue")
def shape(ns):
    cut=[i for i in range(1,len(ns)) if ns[i]!=ns[i-1]+1]
    return not cut or (len(cut)==1 and cut[0] in (1,len(ns)-1))
exec(pre)
def parts(tot,k,mn):
    if k==1:
        if tot>=mn: yield (tot,)
        return
    for f in range(mn,tot//k+1):
        for r in parts(tot-f,k-1,f): yield (f,)+r
def zz(c): return tuple((c-i//2) if i%2==0 else (i+1)//2 for i in range(c))
tot=inc=oth=0; bad=[]
for n in range(K+1,N+1):
    for legs in parts(n-1,K,1):
        tot+=1
        if build((zz(legs[0]),),legs,1): inc+=1; continue
        for o in sorted(set(permutations(legs))):
            if build((zz(o[0]),),o,1): oth+=1; break
        else: bad.append(legs)
    print('through n=%d: increasing order %d, another order %d, none %d of %d'%(n,inc,oth,len(bad),tot),flush=True)
print('K=%d n<=%d block-or-block+stray: increasing %d, other order %d, none %s'%(K,N,inc,oth,bad))
