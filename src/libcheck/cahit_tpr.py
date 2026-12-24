# t(p,r): centre c joined to a and b; a has p leaves, b has r leaves. Can c get the smallest label (0) in a graceful labelling?
import sys
def can(p,r):
    n=p+r+3; E=[(0,1),(0,2)]+[(1,3+i) for i in range(p)]+[(2,3+p+i) for i in range(r)]
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    lab=[-1]*n; lab[0]=0; usedL=[False]*n; usedL[0]=True; usedD=[False]*n
    # label a, b first, then leaves: leaves of a need differences; do by remaining differences
    def leaves(node,cnt,la,avail_d):
        return
    def rec_ab():
        for la in range(1,n):
            for lb in range(1,n):
                if la==lb or la==lb: continue
                da,db=la,lb
                if da==db: continue
                # remaining labels and differences
                L=[x for x in range(1,n) if x not in (la,lb)]
                D=set(range(1,n))-{da,db}
                # each remaining label x goes to a (diff |x-la|) or b (diff |x-lb|); need p to a, all diffs distinct = D
                def go(i,ca,used):
                    if i==len(L): return ca==p
                    x=L[i]
                    d=abs(x-la)
                    if ca<p and d in D and d not in used:
                        used.add(d)
                        if go(i+1,ca+1,used): return True
                        used.discard(d)
                    d=abs(x-lb)
                    if (i-ca)<r and d in D and d not in used:
                        used.add(d)
                        if go(i+1,ca,used): return True
                        used.discard(d)
                    return False
                if go(0,0,set()): return True
        return False
    return rec_ab()
N=int(sys.argv[1])
for n in range(5,N+1):
    row=[]
    for p in range(1,n-3):
        r=n-3-p
        if p<r: continue
        row.append(f"t({p},{r}):{'Y' if can(p,r) else 'n'}")
    print(n,' '.join(row))
