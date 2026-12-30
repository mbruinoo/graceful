"""small whole trees, tested from the definition; pieces labelled by an independent solver (CP-SAT), so nothing of the authors' is used.
 also Theorem C stacks (exact counts)"""
from words import *; from ortools.sat.python import cp_model
import networkx as nx
def solve(w,p,q,T=60):
    col,ed,sp=struct(w); n=len(col); k=[col.count(0),col.count(1)]; m=cp_model.CpModel()
    v=[m.NewIntVar(0,k[c]-1,'') for c in col]
    for c in(0,1): m.AddAllDifferent([v[i] for i in range(n) if col[i]==c])
    s=[m.NewIntVar(0,n-2,'') for _ in ed]
    for x,(a,b) in zip(s,ed): m.Add(x==v[a]+v[b])
    m.AddAllDifferent(s); m.Add(v[sp[0]]==p); m.Add(v[sp[-1]]==q)
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=T; S.parameters.num_workers=2; r=S.Solve(m)
    return [S.Value(x) for x in v] if r in(cp_model.OPTIMAL,cp_model.FEASIBLE) else ('none' if r==cp_model.INFEASIBLE else 'time')
def whole(S):
    """assemble the full tree with every node's place; test alpha + graceful from the definition; return word tree"""
    o,ed=S; off=[0,0]; nd=[];E=[];idx={}
    for b in o:
        u=b.kind=='U'; col,e,sp=struct(b.w[1:] if u else b.w,u); c0=b.ends['u'] if u else b.ends['first']; col=[(c+c0)%2 for c in col]
        if u: 
            pl=next(p for t in(T4,A_,B_) for w,(p,) in t.items() if w==b.w[1:] and p[0]==b.p['u'])
        else:
            pl=solve(b.w,b.p['first'],b.p['last'])
            if isinstance(pl,str): return pl+' '+b.w+' %s'%b.p
        base=len(nd); nd+=[(c,p+off[c]) for c,p in zip(col,pl)]; E+=[(base+x,base+y) for x,y in e]
        idx[id(b)]=(base+sp[0],base+sp[-1]); off=[off[0]+b.c[0],off[1]+b.c[1]]
    for (b,k),(c,j) in ed: E.append((idx[id(b)][k in('last','x')],idx[id(c)][j in('last','x')]))
    n=len(nd); lab=[off[0]-1-p if c==0 else off[0]+p for c,p in nd]
    assert sorted(lab)==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n)) and all((lab[a]<off[0])!=(lab[b]<off[0]) for a,b in E)
    G=nx.Graph(E); assert nx.is_tree(G) and G.number_of_nodes()==n
    return G
def intended(arms):
    G=nx.Graph(); G.add_node('u')
    for i,w in enumerate(arms):
        _,e,_=struct(w); G.add_edges_from(((i,a),(i,b)) for a,b in e); G.add_edge('u',(i,0))
    return G
gd=lambda w:nodes(w)>=26 and is_open(w)
def shortX():
    while True:
        X=random.choice(['001001','001003','200100','010012','330010'])+rnd(26,gd)
        if '000' not in X: return X
def main(n):
    ok=0;msg=[]
    for _ in range(n):
        R,Y,X=rnd(26,gd),rnd(26,gd),shortX(); cu=0
        def G(c):
            b=flip(([place1(R,1-cu,c)],[])); return b,(b[0][0],'first')
        S=meet(G,X,Y,cu,B_); test(S); r=whole(S)
        if isinstance(r,str): msg.append(r); continue
        assert nx.is_isomorphic(r,intended([R,X,Y])); ok+=1
    print('Theorem A whole trees right',ok,'of',n,msg)
# --- Theorem C: class M, stacks only
class M_: pass
def leafM(mn): b=M_(); b.w=rnd(mn,gd); b.kids=None; return b
def cM(b,c):
    a=list(cnt(b.w,c))
    if b.kids:
        cu=(c+len(b.w))%2;a[cu]+=1
        for k in b.kids:
            z=cM(k,1-cu);a[0]+=z[0];a[1]+=z[1]
    return a
def KK(b): return 10**9 if b.kids is None else cnt(b.w,0)[0]-6
def tail8(w): return gd(w[8:])
def genM(h):
    if h==0: return leafM(random.choice([26,60,120,400]))
    for _ in range(4000):
        X,Y=genM(random.randint(0,h-1)),genM(random.randint(0,h-1))
        if not tail8(X.w): continue
        t=cM(X,1)[0]-4; d=cM(Y,1)[1]-1-t
        if t>=0 and d>=0 and min(t,d)<=KK(Y):
            b=M_(); b.w=rnd(random.choice([26,40,200]),gd); b.kids=(X,Y); return b
    return leafM(60)
def lab(b,w,c,t):       # b with root word w (perhaps shortened), root colour c, root on place t
    if b.kids is None: x=place1(w,c,t); return ([x],[]),(x,'first')
    tot=[p+q-r for p,q,r in zip(cM(b,c),cnt(w,c),cnt(b.w,c))] if False else None
    K=cnt(w,c)[c]-6
    if t<=K:
        X,Y=b.kids; cu=(c+len(w))%2
        P=next(X.w[:i] for i in range(1,9) if X.w[:i] in A_); pl=A_[P][0]; U=ublk(P,pl,cu)
        R=blk(w[::-1],1-cu,('d',4),t); oX=cM(X,1-cu)[cu]
        Xs,xe=lab(X,X.w[len(P):],1-U.ends['x'],dep(U,'x')); Ys,ye=lab(Y,Y.w,1-cu,oX-4)
        return (([R,U]+Xs[0]+Ys[0]),Xs[1]+Ys[1]+[((R,'first'),(U,'u')),((U,'x'),xe),((U,'u'),ye)]),(R,'last')
    r=cM(b,c)[c]; d=r-1-t; assert 0<=d<=K; s,e=lab(b,w,c,d); return flip(s),e
def thC(n):
    k=0;h2=0
    for _ in range(n):
        b=genM(random.randint(1,3))
        if b.kids is None: continue
        K=KK(b); assert K>=3
        for t in{0,3,K,random.randint(0,K)}:
            s,e=lab(b,b.w,0,t); test(s); assert e[0].p[e[1]]==t; k+=1
        h2+=any(x.kids for x in b.kids)
    print('Theorem C stacks right',k,'with a branching branch',h2)
if __name__=='__main__':
    random.seed(int(sys.argv[1])); thC(150); main(int(sys.argv[2]))
