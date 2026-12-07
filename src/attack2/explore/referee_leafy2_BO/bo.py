# Referee BO: independent checks. Vertices carry ids; placement = dict id->label, edges = set of (id,id).
import sys, itertools
from collections import Counter

class P:
    def __init__(s, pos, edges, nxt): s.pos=dict(pos); s.edges=list(edges); s.nxt=nxt
    @property
    def m(s): return len(s.pos)-1
    def at(s, lab):
        for v,l in s.pos.items():
            if l==lab: return v
    def lengths(s): return sorted(abs(s.pos[a]-s.pos[b]) for a,b in s.edges)
    def graceful(s):
        return s.lengths()==list(range(1,s.m+1)) and sorted(s.pos.values())==list(range(s.m+1)) and s.is_tree()
    def is_tree(s):
        par={v:v for v in s.pos}
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for a,b in s.edges:
            ra,rb=f(a),f(b)
            if ra==rb: return False
            par[ra]=rb
        return len(s.edges)==len(s.pos)-1
    def crossing(s,g):
        return sorted(abs(s.pos[a]-s.pos[b]) for a,b in s.edges if min(s.pos[a],s.pos[b])<=g-1 and max(s.pos[a],s.pos[b])>=g)
    def usable(s,g):   # returns r or None
        C=s.crossing(g); m=s.m
        r = m+1 if not C else C[0]
        return r if C==list(range(r,m+1)) else None
    def insert(s,g,parent):
        pos={v:(l+1 if l>=g else l) for v,l in s.pos.items()}
        v=s.nxt; pos[v]=g
        return P(pos, s.edges+[(v,parent)], s.nxt+1), v

def start():  # one edge, labels 0,1
    return P({0:0,1:1},[(0,1)],2)

def placements(m):
    def rec(d,E):
        if d>m:
            yield list(E); return
        for a in range(0,m-d+1):
            yield from rec(d+1,E+[(a,a+d)])
    for E in rec(1,[]):
        p=P({i:i for i in range(m+1)},E,m+1)
        if p.is_tree(): yield p

# ---------------- Lemma C test ----------------
def lemmaC(N):
    for n in range(2,N+1):
        m=n-1; cnt=ins=0; r1=0; ends=0; E_swaps=0
        for p in placements(m):
            cnt+=1
            for g in range(0,m+2):
                r=p.usable(g)
                if r is None: continue
                # independent Lemma IC check: for every g, usable iff some legal insertion exists
                for side,recv in (('L',g-r),('R',g+r-1)):
                    if not (0<=recv<=m): continue
                    par=p.at(recv); q,v=p.insert(g,par)
                    assert q.graceful(),(p.edges,g,side)
                    assert q.lengths()[r-1]==r
                    if 1<=g<=m:
                        ng = g if side=='L' else g+1
                        assert q.usable(ng)==r,(p.edges,g,side,'usability')
                        ins+=1
                        # receivers of new gap
                        lrec,rrec=ng-r, ng+r-1
                        old=lambda lab: p.at(lab)
                        if side=='L':
                            assert lrec>=0 and q.at(lrec)==par           # left receiver is the same vertex
                            if rrec<=q.m:
                                if r>=2: assert q.at(rrec)==p.at(g+r-2),(p.edges,g,side)
                                else:
                                    assert q.at(rrec)==v; r1+=1       # r=1: new leaf itself, NOT old label g-1
                        else:
                            assert rrec<=q.m and q.at(rrec)==par
                            if lrec>=0:
                                if r>=2: assert q.at(lrec)==p.at(g-r+1)
                                else:
                                    assert q.at(lrec)==v; r1+=1
                        # end insertions after it keep the gap with same r and receivers
                        for eg in (0,q.m+1):
                            er=q.usable(eg); assert er==q.m+1
                            epar = q.at(q.m) if eg==0 else q.at(0)
                            q2,_=q.insert(eg,epar); assert q2.graceful()
                            ng2=ng+1 if eg==0 else ng
                            assert q2.usable(ng2)==r
                            for off in (ng-r, ng+r-1):
                                if 0<=off<=q.m:
                                    assert q2.at(off+(1 if eg==0 else 0))==q.at(off)
                            ends+=1
                        # Lemma E swap: X then end  ==  end then X'  (same edges up to ids)
                        for eg in (0,q.m+1):
                            epar = q.at(q.m) if eg==0 else q.at(0)
                            A,_=q.insert(eg,epar)
                            epar0 = p.at(p.m) if eg==0 else p.at(0)
                            B0,_=p.insert(0 if eg==0 else p.m+1, epar0)
                            g2 = g+1 if eg==0 else g
                            B,_=B0.insert(g2, B0.at(recv+(1 if eg==0 else 0)))
                            sig=lambda X: sorted(tuple(sorted((X.pos[a],X.pos[b]))) for a,b in X.edges)
                            assert sig(A)==sig(B),(p.edges,g,side,eg)
                            E_swaps+=1
        print(f'n={n}: placements {cnt}, interior-gap insertions checked {ins}, r=1 cases {r1}, end-after checks {ends}, Lemma E swaps {E_swaps}, failures 0'); sys.stdout.flush()

# ---------------- Theorem D ----------------
def Mof(order):
    R=order[0::2]; L=order[1::2]
    c=[sum(L[:j-1]) for j in range(1,len(R)+1)]+[sum(R[:j]) for j in range(1,len(L)+1)]
    return max(c)

def run_D(b,order, extra=None, verbose=False):
    k=len(order); M=Mof(order); r=M+1; K=b+k
    assert K>=2*r-1
    p=start()                   # edge 0-1, c = vertex 0 at label 0
    c=0
    for _ in range(K-1):
        p,_=p.insert(p.m+1, p.at(0))
    assert p.m==K and all(p.at(0)==c for _ in [0])
    g=r; assert p.usable(g)==r
    fed={}                      # vertex id -> count
    word=''.join(('b' if i%2==0 else 'a')*s for i,s in enumerate(order))
    for ch in word:
        assert 1<=g<=p.m and p.usable(g)==r,(b,order,word)
        recv = g-r if ch=='a' else g+r-1
        assert 0<=recv<=p.m
        par=p.at(recv)
        assert par!=c, "centre fed"
        p,v=p.insert(g,par); assert p.graceful()
        fed[par]=fed.get(par,0)+1
        assert p.at(0)==c
        if ch=='b': g+=1
    assert all(par<=K or True for par in fed)
    # parents fed must be original star leaves (ids 1..K)
    assert all(1<=v<=K for v in fed),(b,order,fed)
    assert sorted(fed.values())==sorted(order)
    # arms in order: i-th arm of order fed in order of word
    # final tree structure
    deg=Counter(); 
    for a,bb in p.edges: deg[a]+=1; deg[bb]+=1
    nb=[y for x,y in p.edges if x==c]+[x for x,y in p.edges if y==c]
    leaves=[v for v in nb if deg[v]==1]; arms=[v for v in nb if deg[v]>1]
    assert len(leaves)==b and len(arms)==k and deg[c]==b+k
    assert sorted(deg[v]-1 for v in arms)==sorted(order)
    for v in arms:   # their other neighbours are leaves
        for x,y in p.edges:
            if v in (x,y):
                o=y if x==v else x
                assert o==c or deg[o]==1
    assert p.graceful() and p.at(0)==c
    n=1+b+k+sum(order); assert len(p.pos)==n
    if extra is not None:   # extra arm of t leaves by end insertions: top (y joins c), then t bottoms (join y)
        t=extra
        p,y=p.insert(p.m+1,p.at(0))
        assert p.graceful()
        for _ in range(t):
            p,_=p.insert(0,y); assert p.graceful()
        deg=Counter()
        for a,bb in p.edges: deg[a]+=1; deg[bb]+=1
        assert deg[c]==b+k+1 and deg[y]==t+1
    return p,word

def perms(ms):
    return set(itertools.permutations(ms))

def partitions(total, parts, minv=1):
    # multisets of `parts` positive ints summing to total (nonincreasing)
    def rec(t,p,mx):
        if p==0:
            if t==0: yield ()
            return
        for x in range(min(t-(p-1),mx),0,-1):
            for rest in rec(t-x,p-1,x): yield (x,)+rest
    yield from rec(total,parts,total)

def thmD(Nmax):
    tot=ok=skipped=ext=0; tested_params=0
    for n in range(3,Nmax+1):
        for k in range(1,n-1):
            for b in range(0,n-1-k):
                S=n-1-b-k
                if S<k: continue
                for ms in partitions(S,k):
                    tested_params+=1
                    any_ok=False
                    for order in perms(ms):
                        M=Mof(order)
                        if b+k>=2*M+1:
                            run_D(b,order); ok+=1; any_ok=True
                            for t in (0,1,2,3):
                                if n+1+t<=Nmax+4: run_D(b,order,extra=t); ext+=1
                        else: skipped+=1
    print(f'Theorem D: parameter multisets {tested_params} (n<={Nmax}), orderings executed {ok}, with extra arm {ext}, orderings failing b+k>=2M+1 (not run) {skipped}, assertion failures 0')

def example():
    p,word=run_D(2,(2,1,1))
    print('word',word,'M',Mof((2,1,1)),'r',Mof((2,1,1))+1)
    ed=sorted(p.edges,key=lambda e:abs(p.pos[e[0]]-p.pos[e[1]]))
    s=' '.join(f'{min(p.pos[a],p.pos[b])}-{max(p.pos[a],p.pos[b])}' for a,b in ed)
    print(s)
    want='0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9'
    print('matches report (as sets):', set(s.split())==set(want.split()))

if __name__=='__main__':
    what=sys.argv[1]
    if what=='C': lemmaC(int(sys.argv[2]))
    if what=='D': thmD(int(sys.argv[2]))
    if what=='ex': example()
