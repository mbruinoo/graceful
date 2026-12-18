# Leg-by-leg build with backtracking: if the next leg cannot go in, go back and take a different insert one level up.
#   python3 spiderbt.py TL B legs...     (B = different seeds tried per level)
import sys,time
a=sys.argv[1:]; B=int(a[1]); legs=sorted(int(v) for v in a[2:])
sys.argv=[sys.argv[0],a[0],'none']
src=open('spiderseq.py').read().split("if a[0]=='rand'")[0]; exec(src)
calls=0; t0=time.time()
def rec(f,i):
    global calls
    if i==len(legs): return f
    seen=set()
    for seed in range(B):
        calls+=1; r,g=insert(f,legs[i],seed+17*i)
        print('  level %d (leg %d) seed %d: %s  [%.0fs]'%(i,legs[i],seed,r,time.time()-t0),flush=True)
        if r=='no': return None            # this placement admits no insert at all
        if r!='yes': continue
        key=str(g)
        if key in seen: continue
        seen.add(key); h=rec(g,i+1)
        if h: return h
    return None
k=legs[0]; f=rec([[(k-i//2) if i%2==0 else (i+1)//2 for i in range(k)]],1)
if f:
    ds=[]; 
    for l in f:
        prev=0
        for v in l: ds.append(abs(v-prev)); prev=v
    assert sorted(ds)==list(range(1,sum(legs)+1))
    print('BUILT',legs,'legs in insertion order:',f)
else: print('NOT BUILT within the tries',legs)
