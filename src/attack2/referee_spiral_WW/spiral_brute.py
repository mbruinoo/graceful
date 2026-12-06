# Brute-force test of the Spiral Lemma (REPORT.md section 2), m <= 13, all X containing 0.
import sys
def test(m):
    tested=0; fails=[]; degenerate=0
    for mask in range(1<<m):
        X=[0]+[i+1 for i in range(m) if mask>>i&1]
        S=set(X); N=len(X)-1
        nlo=(N+2)//2          # ceil((N+1)/2)
        Lo=X[:nlo]; Hi=X[nlo:]
        if not Hi:            # |X|=1: zigzag has no steps, Hi empty; hypothesis not meaningful
            degenerate+=1; continue
        maxLo=Lo[-1]; minHi=Hi[0]
        holes=[h for h in range(1,m+1) if h not in S]
        if any(maxLo<h<minHi for h in holes): continue   # hypothesis fails
        tested+=1
        # zigzag x0,xN,x1,xN-1,...
        path=[]; i,j=0,N; turn=0
        while i<=j:
            if turn==0: path.append(X[i]); i+=1
            else: path.append(X[j]); j-=1
            turn^=1
        assert sorted(path)==X
        steps=[abs(path[k+1]-path[k]) for k in range(len(path)-1)]
        shadows=[]
        for h in holes:
            if h<maxLo:
                j=sum(1 for x in Lo if x<h)
                f=sorted(Hi,reverse=True)[j-1]
            else:                      # h>minHi
                assert h>minHi
                j=sum(1 for x in Hi if x>h)
                f=X[j]
            shadows.append(abs(f-h))
        ok = (sorted(steps+shadows)==list(range(1,m+1)))
        if not ok: fails.append((X,steps,shadows))
    return tested,fails,degenerate
tot=0
for m in range(1,14):
    t,f,d=test(m); tot+=t
    print(f"m={m}: hypothesis-satisfying X tested={t}, failures={len(f)}, degenerate |X|=1 skipped={d}")
    for x in f[:3]: print("  FAIL",x)
print("total tested",tot)
