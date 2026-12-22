# deepen.py IN OUT ROUNDS PERKIND TL : spread a pool of ready lines by steps that re-place at most 3 arcs (tree, v, p unchanged); one line is kept for each (tree, set of directions), at most PERKIND kinds per tree.
import sys,random,time; sys.path[:0]=['src/ready','src/skel']; from settle import *; from collections import defaultdict
I,Ou,rounds,per,TL=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); T0=time.time(); R=random.Random(5)
P=defaultdict(dict); new=[]
def put(L):
    out=[]
    for l,d in zip(L,dirs(L)):
        f=d.split(' |'); k=tuple(sorted(t.split(':')[0] for t in f[3].split())) if len(f)>3 else ()
        if k not in P[f[0]] and len(P[f[0]])<per: P[f[0]][k]=l; out.append(l)
    return out
new=put([l.rstrip('\n') for l in open(I) if ' |' in l]); n0=len(new)
for r in range(rounds):
    R.shuffle(new); nx=[]
    for i in range(0,len(new),200):
        if time.time()-T0>TL: break
        o=run([O+'near','3','40','3000000'],'\n'.join(f"0 0 0 {l.split(' |')[0]} ; {l}" for l in new[i:i+200])+'\n',ALLK='1'); nx+=put(sorted({l[2:] for l in o if l[0]=='='}))
    new=nx
    if not new: break
A=[l for d in P.values() for l in d.values()]; open(Ou,'w').write('\n'.join(A)+'\n'); print(I,'->',Ou,n0,'to',len(A),'lines on',len(P),'trees, largest kinds',max(map(len,P.values())),'%.0f s'%(time.time()-T0))
