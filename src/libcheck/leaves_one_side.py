"""Barrientos and Minion 2017 ask for trees S with a side A such that hanging ANY numbers of leaves on the nodes of A gives a tree with an
alpha-labelling; they give one tree besides the paths (four legs of 3 edges, A = the 5 nodes at even distance from the centre).
Here: more such trees, built with the joining rule (Kotzig 1973, Lemma 5) and checked on the bare tree.
 family V  : v with branches i = 1..m, m >= 3; branch i is v - c_i - a_i, and a_i has i-1 leaves. A = {v, a_1..a_m}. This is Corollary V (README 39).
 tripod    : three legs of 3 edges, A = centre and the three nodes at distance 2.
 chain     : their tree again and again: the last a of one joined to an end leaf of the first a of the next
           (that a then has a second end leaf).
   python3 leaves_one_side.py 400"""
import random,sys
def join(X,v,C,c):
    """X, C: (adjacency edges, place, side) with place(v) or depth(v) = depth(c); lay X outside, C inside, add edge vc. v, c end on opposite sides."""
    (Ex,px,sx),(Ec,pc,sc)=X,C
    a=[sum(1 for u in sx if sx[u]==s) for s in (0,1)]
    if sc[c]==sx[v]: sc={u:1-s for u,s in sc.items()}
    # sum of the joining edge must be |X|-1: place(v) + |other side of X| + place(c) = |X|-1, i.e. place(c) = depth(v)
    if pc[c]!=a[sx[v]]-1-px[v]: return None
    return Ex+Ec+[(v,c)],{**px,**{u:p+a[sc[u]] for u,p in pc.items()}},{**sx,**sc}
def rev(L):
    E,p,s=L; a=[sum(1 for u in s if s[u]==q) for q in (0,1)]
    return E,{u:a[s[u]]-1-p[u] for u in p},s
def good(L,edges):
    E,p,s=L; n=len(p); a=sum(1 for u in s if s[u]==0)
    key=lambda e:tuple(sorted(e))
    if sorted(map(key,E))!=sorted(map(key,edges)): return False
    num={u:p[u] if s[u]==0 else n-1-p[u] for u in p}
    return sorted(num.values())==list(range(n)) and all((num[u]<a)==(s[u]==0) for u in p) and \
        sorted(abs(num[x]-num[y]) for x,y in edges)==list(range(1,n))
def star(c,leaves): # centre c on place 0 of its side
    return [(c,l) for l in leaves],{c:0,**{l:i for i,l in enumerate(leaves)}},{c:0,**{l:1 for l in leaves}}
def rooted(tag,m,want): # c - a - m leaves, c on place `want` (0..m)
    L=[f'{tag}l{i}' for i in range(m)]; L.insert(want,f'{tag}c'); return star(f'{tag}a',L)
def spider(tag,leaves_v,ms):
    """v with leaves_v leaves and branches c-a-(m_i leaves); try orders and both ways round"""
    v=tag+'v'; best=[None]
    def go(X,rest):
        if best[0] is not None: return
        if not rest: best[0]=X; return
        for i in rest:
            for Y in (X,rev(X)):
                E,p,s=Y; d=sum(1 for u in s if s[u]==s[v])-1-p[v]
                if d<=ms[i]:
                    Z=join(Y,v,rooted(f'{tag}{i}',ms[i],d),f'{tag}{i}c'); go(Z,[j for j in rest if j!=i])
                    if best[0] is not None: return
    go(star(v,[f'{tag}w{i}' for i in range(leaves_v)]),list(range(len(ms)))); return best[0]
def edges_spider(tag,lv,ms):
    E=[(tag+'v',f'{tag}w{i}') for i in range(lv)]
    for i,m in enumerate(ms): E+=[(tag+'v',f'{tag}{i}c'),(f'{tag}{i}c',f'{tag}{i}a')]+[(f'{tag}{i}a',f'{tag}{i}l{j}') for j in range(m)]
    return E
def bm(tag,lv,m0,m1,m3,m4):
    """their tree with v on place 2: a's on places 0,1,(v),3,4. Rebuilt with joins so that a_0 is on place 0 and a_4 on the last place."""
    st=[]
    # stars nested from outside: a0, a1, v, a3, a4; connectors c_i chosen in each star so the four extra edges fill the missing sums
    names=[f'{tag}0a',f'{tag}1a',tag+'v',f'{tag}3a',f'{tag}4a']; ms=[m0,m1,lv,m3,m4]; place={};side={};E=[];pB=0
    # connector position inside its star, counted from the outer end
    con={0:m0-1,1:m1,3:0,4:1}
    for q,(c,m) in enumerate(zip(names,ms)):
        L=[f'{tag}{q}l{j}' if q!=2 else f'{tag}w{j}' for j in range(m)]
        if q!=2: L.insert(con[q],f'{tag}{q}c'); 
        place[c]=q;side[c]=0
        for l in L: place[l]=pB;side[l]=1;pB+=1;E.append((c,l))
    for q in (0,1,3,4): E.append((tag+'v',f'{tag}{q}c'))
    return E,place,side
def ebm(tag,lv,ms):
    E=[(tag+'v',f'{tag}w{i}') for i in range(lv)]
    for q,m in zip((0,1,3,4),ms): E+=[(tag+'v',f'{tag}{q}c'),(f'{tag}{q}c',f'{tag}{q}a')]+[(f'{tag}{q}a',f'{tag}{q}l{j}') for j in range(m)]
    return E
if __name__=='__main__':
    R=random.Random(1); N=int(sys.argv[1]); r=lambda:R.choice([0,0,1,2,3,R.randrange(30)])
    ok=dict(V=0,tripod=0,tetrapod=0,chain=0)
    for _ in range(N):
        m=R.randrange(3,8); lv=r(); ms=[i+r() for i in range(m)]
        X=star('v',[f'w{i}' for i in range(lv)])
        for i in range(m):                                   # Corollary V: v stays on place 0, branch i asked for place i
            X=join(X,'v',rooted(str(i),ms[i],i),f'{i}c')
        ok['V']+=X is not None and X[1]['v']==0 and good(X,edges_spider('',lv,ms))
        ms=[1+r() for _ in range(3)]; X=spider('',lv,ms); ok['tripod']+=X is not None and good(X,edges_spider('',lv,ms))
        ms=[1+r() for _ in range(4)]; X=spider('',lv,ms); ok['tetrapod']+=X is not None and good(X,edges_spider('',lv,ms))
        k=R.randrange(2,7); P=[(r(),[2+r()]+[1+r() for _ in range(3)]) for _ in range(k)]; X=None; E=[]
        for t,(lv,ms) in enumerate(P):
            tag=f't{t}_'; Y=bm(tag,lv,*ms); E+=ebm(tag,lv,ms)
            if X is None: X=Y
            else:
                e=(f't{t-1}_4a',f'{tag}0l0'); X=join(X,e[0],Y,e[1]); E.append(e)
                if X is None: break
        ok['chain']+=X is not None and good(X,E)
    print('built and checked, of',N,'each:',ok)
