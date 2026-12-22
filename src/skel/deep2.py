# deep2.py IN OUT SIZE BOX PERKIND TL : like deepen.py, but starts at every choice of leaf numbers up to BOX (pool lines doubled to there), so that the bigger trees give more directions.
import sys,random,time,itertools; sys.path[:0]=['src/ready','src/skel']; from aim import *; from collections import defaultdict
I,Ou,s,B,per,TL=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]); T0=time.time(); R=random.Random(5)
A=[l.rstrip('\n') for l in open(I) if ' |' in l]; low=Low(A); P=defaultdict(dict)
def put(L):
    out=[]
    for l,d in zip(L,dirs(L)):
        f=d.split(' |'); k=tuple(sorted(t.split(':')[0] for t in f[3].split())) if len(f)>3 else ()
        if k not in P[f[0]] and len(P[f[0]])<per: P[f[0]][k]=l; out.append(l)
    return out
put(A); st=[]; miss=0; n=0
from skel import mins
for c in skeletons(s):
    K,p=tree(c); m=mins(K,p); fr=[u for u in range(1,s) if u!=p]; done=set()
    for q in itertools.product(*[range(m[u],B+1) for u in fr]):
        a=list(m)
        for u,x in zip(fr,q): a[u]=x
        t=code(K,p,a)
        if t in done: continue
        done.add(t); n+=1; L=low.at(c,tuple(nums(t)),4,R); miss+=not L; st+=L
R.shuffle(st); new=put(st); 
while new and time.time()-T0<TL:
    o=run([O+'near','3','30','2000000'],'\n'.join(f"0 0 0 {l.split(' |')[0]} ; {l}" for l in new[:150])+'\n',ALLK='1'); new=new[150:]+put(sorted({l[2:] for l in o if l[0]=='='}))
    # shortest first keeps rows even
    new.sort(key=lambda l:len(P[l.split(' |')[0]]))
A=[l for d in P.values() for l in d.values()]; open(Ou,'w').write('\n'.join(A)+'\n'); print(I,'->',Ou,'trees',n,'without a line',miss,'lines',len(A),'per tree %.1f'%(len(A)/len(P)),'left',len(new),'%.0f s'%(time.time()-T0))
