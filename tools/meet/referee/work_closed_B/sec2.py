"""sec2.py M: every closed build with M brackets (all label/length choices, v on 0). Checks Lemma 1, the eight steps, Lemma 2, the
consequence (last node alone / all nodes in reverse, by deleting and closing up, T1 not assumed), and the stack machine's fingers."""
import sys
M=int(sys.argv[1]); cnt=[0,0,0]
def graceful(e,k): return sorted(abs(a-b) for a,b in e)==list(range(1,k+1))
def close(e,p): return [(a-(a>p),b-(b>p)) for a,b in e]
def peelall(e,order):
    e=list(e); order=list(order)
    while order:
        p=order.pop(); d=[x for x in e if p in x]
        if len(d)!=1: return False
        e=close([x for x in e if x!=d[0]],p); order=[o-(o>p) for o in order]
        if not graceful(e,len(e)): return False
    return True
def rec(e,order,p,P,q,Q,allxy,L,H,a,b):
    r=P-p+1
    if r==0:
        last=order[-1]; one=close(e[:-1],last); ok=graceful(one,M-1); cnt[0]+=1; cnt[1]+=ok
        assert ok==allxy; assert peelall(e,order)==allxy; return
    cross={abs(u-w) for u,w in e if min(u,w)<p and max(u,w)>P}; lng={abs(u-w) for u,w in e if abs(u-w)>Q}
    sep=cross==lng; assert sep==allxy or r==1 and (sep or not allxy); assert sep==allxy
    if sep: assert graceful([tuple(z-r if z>P else z for z in x) for x in e],M-r)
    if allxy: assert a==p-q and M-b==P+q and a==len(L)-q and b==len(H)-q
    used={0,*order}; seen=set()
    for w in {p,P}:
        for l in {q,Q}:
            for u in (w-l,w+l):
                if u in used:
                    xy=u in (p-q,P+q); L2,H2,a2,b2=L,H,a,b
                    if allxy and xy:
                        fa=u==p-q
                        if fa: assert L[a]==u
                        else: assert H[b]==u
                        if r>1:
                            toH=w==P; fwd=(toH==fa); assert fwd==(l==Q)
                            L2,H2=(L,H+[w]) if toH else (L+[w],H)
                            if fa: b2=b+(1 if fwd else -1)
                            else: a2=a+(1 if fwd else -1)
                    rec(e+[(u,w)],order+[w],p+(w==p),P-(w==P and w!=p),q+(l==q),Q-(l==Q and l!=q),allxy and xy,L2,H2,a2,b2)
rec([],[],1,M,1,M,True,[0],[],0,-1)
print("M=%d closed builds %d, last node comes off alone %d; no exception"%(M,cnt[0],cnt[1]))
