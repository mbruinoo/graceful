import sys,os; sys.argv=['x','0','0']; os.environ['DIST']='1'
src=open('longer_all.py').read().split("tot=bad=0")[0].replace("N,EX=int(sys.argv[1]),int(sys.argv[2])","N,EX=0,0")
exec(src)
for L in (1,2,3,4,5): I[L]=ins_for(L)
s=(1,2,3,4); labs=labellings(s); bad=[f for f in labs if not I[5](f)]; print('refuse 5:',bad)
lev={((1,),)}
for L in s[1:]: lev={g for f in lev for g in I[L](f)}
print('reachable increasing:',len(lev),'of',len(labs),'; refusers reachable:',[f in lev for f in bad])
import itertools
def reach_any(f):
    if len(f)==1: return f[0]==tuple((len(f[0])-i//2) if i%2==0 else (i+1)//2 for i in range(len(f[0])))
    for i in range(len(f)):
        rest=[l for k,l in enumerate(f) if k!=i]; rank={v:t+1 for t,v in enumerate(sorted(v for l in rest for v in l))}
        g=tuple(tuple(rank[v] for v in l) for l in rest)
        ds=sorted(abs(a-b) for l in g for a,b in zip((0,)+l,l))
        if ds==list(range(1,len(ds)+1)) and reach_any(g): return True
    return False
print('refusers reachable in any leg order:',[reach_any(f) for f in bad])
