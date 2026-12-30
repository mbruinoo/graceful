# Every spider with six legs.
#   python3 sixlegs.py rest          the multisets of six legs none of whose triples is good: a graceful labelling of each
#   python3 sixlegs.py random N S    N random six-leg spiders (short legs included): labelling built and checked
# A "good" triple is one not among the twelve; it has an alpha-labelling with 0 on the centre (THREELEGS.md). The other
# three legs need only a graceful labelling with 0 on the centre; then the two are glued at the centres (Huang, Kotzig
# and Rosa 1982).
import sys, subprocess, itertools, random, time, os
from check import build
from cegar import parse
from verify6 import graceful
EXC=[(1,2,2),(2,2,2),(2,2,3),(2,2,4),(2,2,6),(2,3,3),(2,4,4),(3,3,3),(3,4,4),(4,4,4),(4,4,5),(4,4,6)]

def spider_edges(legs): return [((i,j-1) if j>1 else 'u',(i,j)) for i,n in enumerate(legs) for j in range(1,n+1)]

def search(legs, limit=10**8):
    """a graceful labelling with 0 on the centre, edges placed longest first (backtracking)"""
    edges=spider_edges(legs); m=len(edges); f={'u':0}; used={0}; steps=[0]
    def go(d):
        if d==0: return True
        for u,v in edges:
            for x,y in ((u,v),(v,u)):
                if x in f and y not in f:
                    for z in (f[x]+d,f[x]-d):
                        if 0<=z<=m and z not in used:
                            steps[0]+=1; f[y]=z; used.add(z)
                            if go(d-1): return True
                            del f[y]; used.discard(z)
        return False
    assert go(m) and graceful(edges,f), legs
    return f

def alpha(t):
    """labelling of the good three-leg spider t (ascending): arrangement and cut points from side3, built and checked"""
    o=subprocess.run(['./side3','-all','3']+[str(x) for x in t],capture_output=True,text=True,timeout=600,
                     env=dict(os.environ,FIRST='1')).stdout.split('\n')[0]
    assert o.startswith('k '),t
    h,cuts=parse(o)
    return build(h,cuts,*t)

def inside_out(f,lam,m): return {k:(lam-x if x<=lam else m+lam+1-x) for k,x in f.items()}

def six(legs):
    for pick in itertools.combinations(range(6),3):
        t=tuple(legs[i] for i in pick)
        if t not in EXC: break
    else: return None
    rest=[legs[i] for i in range(6) if i not in pick]
    f1,lam=alpha(t)                                   # alpha, centre on lam = end of its half
    m1=sum(t); m2=sum(rest)
    if tuple(rest) in EXC: g=search(rest)             # graceful, centre on 0
    else:
        f2,lam2=alpha(tuple(rest)); g=inside_out(f2,lam2,m2)
    assert g['u']==0
    out={k if k=='u' else (0,)+k:(x if x<=lam else x+m2) for k,x in f1.items()}
    for k,x in g.items():
        if k!='u': out[(1,)+k]=x+lam
    edges=[(u if u=='u' else (s,)+u,(s,)+v) for s,L in enumerate((t,rest)) for u,v in spider_edges(L)]
    assert graceful(edges,out),legs
    return 1+m1+m2

if __name__=="__main__":
    if sys.argv[1]=='rest':
        small=[L for L in itertools.combinations_with_replacement(range(1,7),6)
               if all(t in EXC for t in itertools.combinations(L,3))]
        for L in small: search(list(L))
        print(len(small),"six-leg spiders without a good triple, each with a graceful labelling found:",small)
    else:
        rng=random.Random(int(sys.argv[3])); done=0; big=0; t0=time.time()
        while done<int(sys.argv[2]) and time.time()-t0<float(sys.argv[4]):
            kind=rng.randrange(3)
            L=sorted(rng.choice([rng.randint(1,6),rng.randint(1,12),rng.randint(1,[30,8,60][kind])]) for _ in range(6))
            n=six(L)
            if n: done+=1; big=max(big,n)
        print("six-leg spiders labelled and checked:",done,"largest",big,"nodes")
