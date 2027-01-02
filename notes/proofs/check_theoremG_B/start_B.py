"""Lemma S of theoremG_B.md: every start, from the edges. Written from the page, own code.
For every tree with <= NMAX nodes and >= 5 piles, every v that is no leaf, every admissible choice
of w, t1, t2, of the further nodes and of the spare.  N is formal: only its parity |W|+1 is used.
Checked: places different; colours (low nodes one colour, high the other); deficits 0..511 each paid
exactly once by start edges, s, y, y'; sum over W even if W lies in the start and the spare.
Path starts: every path from v with at most 6 edges to g, last node y beside g, with the free shift.
Then RUNS random trees with W prescribed near v (so that S3 to S6 are met often).
usage: start_B.py NMAX RUNS"""
import sys, networkx as nx
from itertools import permutations
from collections import Counter
BASE=128  # 2^10 on the page; shorter here for speed
NMAX=int(sys.argv[1]); cnt=Counter(); fails=0

def table(T,v,W,leaf):
    """all (name, low, high, yside, yplace, sparesites) for v. low/high: dict node->place"""
    nb=lambda x,*out:[z for z in T[x] if z not in out]
    def pref(L):               # no leaves where possible
        M=[z for z in L if z not in leaf]; return M or L
    for w in nb(v):
        if w in leaf: continue
        for t1 in pref(nb(v,w)):
            for t2 in pref(nb(w,v)):
                ww,a,b=w,t1,t2
                core={v,ww,a,b}; In=W&core
                if not (W-core) and a in W and b in W:
                    ww,a=a,ww
                    for b2 in pref(nb(ww,v)): yield from rows(T,v,W,leaf,ww,a,b2)
                    continue
                yield from rows(T,v,W,leaf,ww,a,b)

def rows(T,v,W,leaf,w,t1,t2):
    nb=lambda x,*out:[z for z in T[x] if z not in out]
    core={v,w,t1,t2}
    S1=lambda w,t1,t2:('S1',{v:0,t2:1},{w:0,t1:2},'H',1,[(x,z) for x in (v,t2) for z in nb(x,v,w,t1,t2)])
    S2=lambda w,t1,t2:('S2',{v:0,t2:2},{w:0,t1:1},'L',1,[(x,z) for x in (w,t1) for z in nb(x,v,w,t1,t2)])
    if W-core:
        a,b=S1(w,t1,t2),S2(w,t1,t2); ok=[z for z in (a,b) if z[5]]
        assert ok; yield from ok; return
    n=lambda *s:W==set(s)
    if n() or n(w) or n(t1) or n(w,t1) or n(w,t2): yield S1(w,t1,t2); return
    if n(v) or n(t2) or n(v,t1) or n(v,t2): yield S2(w,t1,t2); return
    if n(v,w,t1):
        s=S1(w,t1,t2)
        if s[5]: yield s; return
        for b2 in ([z for z in nb(t1,v) if z not in leaf] or nb(t1,v)): yield S1(t1,w,b2)
        return
    if n(v,w):
        X=[x for x in nb(v,w) if x not in leaf]
        if X:
            for x in X:
                for b in nb(x,v): yield S2(x,w,b)
            return
        found=False
        for b in nb(w,v):
            for c in nb(b,w):
                if c in leaf: continue
                found=True
                for c2 in nb(b,w,c):
                    for d in nb(c,b):
                        yield ('S3',{v:0,b:1,d:3},{t1:0,w:1,c:2,c2:3},'L',2,[(c,z) for z in nb(c,b,d)])
        if found: return
        B=[b for b in nb(w,v) if b not in leaf]
        assert len(B)>=3
        for b,b1,b2 in permutations(B,3):
            for c in nb(b,w): yield ('S4',{v:0,b:1,b1:3},{t1:0,w:1,c:2},'L',2,[(w,b2)])
        return
    if n(v,w,t2):
        s=S2(w,t1,t2)
        if s[5]: yield s; return
        found=False
        for r in nb(t2,w):
            for d in nb(r,t2):
                if d in leaf: continue
                found=True
                for d2 in nb(r,t2,d):
                    for e in nb(d,r):
                        yield ('S5',{v:0,t2:1,d:2,d2:3},{t1:0,w:1,r:2,e:4},'H',3,[(d,z) for z in nb(d,r,e)])
        if found: return
        R=[r for r in nb(t2,w) if r not in leaf]
        assert len(R)>=3
        for r,r1,r2 in permutations(R,3):
            for l in nb(r,t2): yield ('S6',{v:0,t2:1,l:2},{t1:0,w:1,r:2,r1:4},'H',3,[(t2,r2)])
        return
    assert False,(W,v,w,t1,t2)

def test(T,W,name,low,high,ys,yp,spares,y=None):
    """ys: side of y. y: node (path starts) or None."""
    global fails
    parN=(len(W)+1)%2; good=True
    st=set(low)|set(high)
    if not spares: good=False; spares=[]
    for i,s in spares:
        if (i in low)==(ys=='L'): good=False; continue    # the spare hangs opposite to y
        for m in (16,17):
            L=dict(low);H=dict(high)
            pi=low.get(i,high.get(i)); ps=m+yp-pi
            L2={p:'n' for p in L.values()}; H2={p:'n' for p in H.values()}
            if len(L2)<len(L) or len(H2)<len(H): good=False
            paid=Counter()
            for a,b in T.subgraph(st).edges():
                if (a in low)==(b in low): good=False; continue
                paid[low.get(a,high.get(a))+low.get(b,high.get(b))]+=1
            paid[pi+ps]+=1
            def put(M,p):
                nonlocal good
                if p in M or p<0: good=False
                M[p]=1
            (Y,O)=(L2,H2) if ys=='L' else (H2,L2)
            if not (y is not None): put(Y,yp)
            put(O,m); put(Y,ps)
            D=len(st)-1
            if {j for j in paid if j!=m+yp}!=set(range(D)): good=False
            for j in range(D,BASE):
                if j!=m+yp: put(O,j-yp); paid[j]+=1
            lowone,highone=(yp,m) if ys=='L' else (m,yp)
            s0=BASE
            while s0<500:
                for j in range(s0,2*s0):
                    if 2*j<3*s0: put(H2,j-lowone)
                    else: put(L2,j-highone)
                    paid[j]+=1
                s0*=2
            if set(paid)!=set(range(s0)) or max(paid.values())!=1: good=False
            if W<=st|{s}:
                num=lambda x:low[x] if x in low else (parN+high[x]) if x in high else (ps if ys=='L' else parN+ps)
                par=sum(num(x) for x in W)%2
                if s in W: cnt['spare in W']+=1; cnt[('flip',par,m)]+=0; flips.setdefault((name,i,s),set()).add(par)
                elif par: good=False
                if name!='path' : cnt['W in start']+=1
    return good

flips={}
def paths(T,v,leaf,W):
    for g,P in nx.single_source_shortest_path(T,v,cutoff=5).items():
        if g in leaf: continue
        for y in T[g]:
            if y in P: continue
            Q=P+[y]
            off=[z for z in T[g] if z not in Q]
            if len(off)<2: continue
            yield Q,off
def place(seq):
    low,high={},{}
    for k,x in enumerate(seq): (high if k%2 else low)[x]=k//2
    return low,high
def dopaths(T,v,leaf,W):
    global fails
    parN=(len(W)+1)%2
    for Q,off in paths(T,v,leaf,W):
        num=lambda l,h:sum(l[x] if x in l else parN+h[x] for x in W)%2
        seqs=[]
        low,high=place(Q)
        if W<=set(Q) and num(low,high):
            m=max(k for k,x in enumerate(Q) if x in W)
            for k in range(1,m+1):
                R=[z for z in T[Q[k-1]] if z not in Q]
                if R and sum(Q[j] in W for j in range(k,len(Q),2))%2:
                    l,h=dict(low),dict(high)
                    M=h if k%2 else l
                    for j in range(k,len(Q),2): M[Q[j]]+=1
                    M[R[0]]=k//2; seqs.append((l,h,R[0]))
            if not seqs: fails+=1; print('no shift',T.edges(),Q,W); continue
            cnt['free shift']+=1
        else: seqs=[(low,high,None)]
        y=Q[-1]; g=Q[-2]
        for l,h,r in seqs:
            ys='L' if y in l else 'H'
            sp=[(g,z) for z in off if z!=r][:2]
            ok=test(T,W,'path',l,h,ys,l.get(y,h.get(y)),sp,y=y); cnt['path']+=1
            if not ok: fails+=1; print('FAIL path',T.edges(),Q,W)

import random
def one(T,v):
    global fails
    leaf={x for x in T if T.degree(x)==1}
    if len({next(iter(T[x])) for x in leaf})<5: return
    W={x for x in T if T.degree(x)%2==0}
    seen=0; flips.clear()
    for name,low,high,ys,yp,sp in table(T,v,W,leaf):
        seen+=1; cnt[name]+=1
        ok=test(T,W,name,low,high,ys,yp,sp)
        if W-set(low)-set(high): cnt['W reaches outside']+=1
        if not ok: fails+=1; print('FAIL',name,T.edges(),v,W)
    if any(len(x)!=2 for x in flips.values()): fails+=1; print('no flip')
    if not seen: fails+=1; print('none',T.edges(),v)
    cnt['pairs']+=1
    dopaths(T,v,leaf,W)
def show(n): print(n,dict((k,c) for k,c in cnt.items() if isinstance(k,str)),'fails',fails,flush=True)
for n in range(6,NMAX+1):
    for T in nx.nonisomorphic_trees(n):
        for v in T:
            if T.degree(v)>1: one(T,v)
    show(n)
# W prescribed inside {v,w,t1,t2}: all other nodes get odd degree
cnt.clear(); rnd=random.Random(7)
for it in range(int(sys.argv[2])):
    T=nx.Graph([(0,1),(0,2),(1,3)]); We={x for x in range(4) if rnd.random()<.6}
    todo=[0,1,2,3]; size=rnd.randint(6,40)
    while todo:
        x=todo.pop(rnd.randrange(len(todo)))
        want=rnd.choice([2,2,4,6]) if x in We else (rnd.choice([1,3,3,5,7]) if len(T)<size else 1)
        if want<T.degree(x): want=T.degree(x)+(T.degree(x)+want)%2
        while T.degree(x)<want: z=len(T); T.add_edge(x,z); todo.append(z)
    one(T,0)
show('prescribed W:')
# the two double stars of stars behind S4 and S6
def stars(chain,lv,c,nb_,lb):   # chain of nodes 0..c, lv leaves at each of 0..c, nb_ further nodes at c with lb leaves
    T=nx.path_graph(c+1)
    def add(x):
        z=len(T); T.add_edge(x,z); return z
    for x,l in enumerate(lv): [add(x) for _ in range(l)]
    for i in range(nb_):
        b=add(c); [add(b) for _ in range(lb[i])]
    return T
cnt.clear()
for nb_ in range(3,7):
    for extra in range(0,4):
        for lb in ([2]*nb_,[2,4]*nb_,[4]*nb_):
            if (1+nb_+extra)%2==0:
                for lv in (1,3): one(stars(None,[lv,extra],1,nb_,lb),0)
                one(stars(None,[1,0,extra],2,nb_,lb),0)
show('S4, S6:'); assert cnt['S4'] and cnt['S6']
sys.exit(fails>0)
