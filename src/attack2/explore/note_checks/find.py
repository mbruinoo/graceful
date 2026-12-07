import sys, itertools
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/moves')
from core import tree, leaves, defect, remove
def allp(n):
    m=n-1
    for pos in itertools.product(*[range(n-d) for d in range(1,m+1)]):
        E=[(pos[d-1],pos[d-1]+d) for d in range(1,m+1)]
        if tree(E,n): yield tuple(sorted(E))
def rem(E): n=len(E)+1; return [v for v in leaves(E,n) if defect(E,v)==0] if len(E)>1 else []
def paths(E):
    R=rem(E)
    if not R: return [[(E,None)]]
    out=[]
    for v in R:
        for p in paths(remove(E,v)): out.append([(E,v)]+p)
    return out
if __name__=="__main__":
  pass
n=int(sys.argv[1]) if __name__=="__main__" else 0; mode=sys.argv[2]
cnt=0
for E in allp(n):
    L=leaves(E,n); R=rem(E); NR=[v for v in L if v not in R]
    if mode=='small':
        # removable leaf in interior, nonremovable leaf, few leaves
        if len(R)==1 and 0<R[0]<n-1 and NR and len(L)==3:
            print(E,'rem',R,'nonrem',NR,[defect(E,v) for v in NR]); cnt+=1
    else:
        P=paths(E); ends={p[-1][0] for p in P}
        assert len(ends)==1
        core=P[0][-1][0]
        if len(core)+1>=5 and len(core)+1<=6 and len(R)>=2:
            seqs={tuple(x[1] for x in p) for p in P}
            print(E,'core',core,'R',R,'nseq',len(seqs)); cnt+=1
    if cnt>=15: break
