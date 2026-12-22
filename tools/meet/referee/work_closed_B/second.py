"""second.py N a,b,c [BX]: second decider for a spider from its centre, sharing nothing with te.cpp. Plain breadth-first over whole levels.
State = (frozenset of unused labels, sorted tuple of (tip label, edges still to go) per leg; shortest unused length). No pruning, no hashing
by hand, bracket m not moved to the front. Prints how far the levels go; 0 states at the last level = NO.
Also returns a build when there is one (parent pointers), which is replayed."""
import sys
def blocks(U): return sum(1 for x in U if x-1 not in U)
def decide(L,BX=2,show=False):
    m=sum(L); s0=(frozenset(range(1,m+1)),tuple(sorted((0,x) for x in L)),1); lev={s0:None}; sizes=[1]; hist=[lev]
    for t in range(m):
        nx={}
        for s in lev:
            U,T,q=s; Q=q+m-t-1
            for l,q2 in ((q,q+1),(Q,q)):
                for i,(u,left) in enumerate(T):
                    if left==0: continue
                    for w in (u-l,u+l):
                        if w in U:
                            V=U-{w}
                            if blocks(V)<=BX:
                                z=list(T); z[i]=(w,left-1) if left>1 else (-1,0)
                                nx.setdefault((V,tuple(sorted(z)),q2),(s,u,w))
        lev=nx; hist.append(lev); sizes.append(len(lev))
        if not lev: break
    ok=sizes[-1]>0 and len(sizes)==m+1
    tr=[]
    if ok:
        s=next(iter(lev))
        for t in range(m,0,-1): s,u,w=hist[t][s]; tr.append((u,w))
        tr.reverse(); used={0}; Y=set(range(1,m+1))
        for u,w in tr:
            l=abs(u-w); assert u in used and w not in used and l in (min(Y),max(Y)); used.add(w); Y.discard(l); assert blocks(set(range(m+1))-used)<=BX
        d=sorted(sum(1 for e in tr if x in e) for x in range(m+1)); assert d==sorted([len(L)]+[1]*len(L)+[2]*(m-len(L)))
    return ok,sizes,tr
if __name__=="__main__":
    L=list(map(int,sys.argv[1].split(","))); BX=int(sys.argv[2]) if len(sys.argv)>2 else 2
    ok,s,tr=decide(L,BX); print("S(%s) nodes %d blocks %d: %s, last level reached %d of %d, states %d"%(sys.argv[1],sum(L)+1,BX,"YES" if ok else "NO",len(s)-1-(not ok),sum(L),sum(s)))
    if ok: print(" ".join("%d>%d"%e for e in tr))
