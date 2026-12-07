"""Design scan 2: T3 = top O ranks [k+1,R], F = [R+1,R+k].  Sources [1,k] cut into <= P intervals; each is mapped
onto an F-interval either by the doubling rotation ('r', odd size) or by reversal ('v', any size).  The F-diffs D
must be distinct inside [m+1,m+R]; the complement C (size O) must be realisable by the odd legs: a set V of O
valleys in [1,k] and a bijection T3 -> V with differences exactly C (checked by backtracking)."""
import sys
from itertools import permutations, product
def dbl(x,p):
    y=(2*x)%p; return p if y==0 else y
def piece_map(a,b,F0,typ):
    s=b-a+1
    if typ=='r': return {a+x-1: F0+dbl(x,s) for x in range(1,s+1)}
    return {a+x: F0+s-x for x in range(s)}
def r1(C, T3, k):
    # assign each tip c (descending) a diff d in C with v=c-d in [1,k], distinct v
    C=sorted(C); T3=sorted(T3, reverse=True); usedv=set(); usedd=[False]*len(C); res={}
    def bt(i):
        if i==len(T3): return True
        c=T3[i]
        for j,d in enumerate(C):
            if usedd[j]: continue
            v=c-d
            if 1<=v<=k and v not in usedv:
                usedd[j]=True; usedv.add(v); res[c]=v
                if bt(i+1): return True
                usedd[j]=False; usedv.discard(v)
        return False
    return res if bt(0) else None
def cuts(a,b,np):
    L=b-a+1
    if np==1:
        yield [(a,b)]; return
    for s in range(1,L):
        for rest in cuts(a+s,b,np-1): yield [(a,a+s-1)]+rest
def scan(m,E,O,P=3,limit=5):
    k=E+O; R=E+2*O; target=set(range(m+1,m+R+1)); out=[]
    for np in range(1,P+1):
        for pcs in cuts(1,k,np):
            for types in product('rv',repeat=np):
                if any(t=='r' and (b-a+1)%2==0 for t,(a,b) in zip(types,pcs)): continue
                for perm in permutations(range(np)):
                    pos=R; mp={}
                    for q in perm:
                        a,b=pcs[q]; mp.update(piece_map(a,b,pos,types[q])); pos+=b-a+1
                    D=[mp[x]-x for x in range(1,k+1)]
                    if len(set(D))<k or not set(D)<=target: continue
                    C=target-set(D)
                    res=r1(C, range(k+1,R+1), k)
                    if res is not None:
                        out.append((pcs,types,perm,sorted(C)))
                        if len(out)>=limit: return out
    return out
if __name__=="__main__":
    m,E,O=map(int,sys.argv[1:4]); P=int(sys.argv[4]) if len(sys.argv)>4 else 3
    for r in scan(m,E,O,P): print(r)
