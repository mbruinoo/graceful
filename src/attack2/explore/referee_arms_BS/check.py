# Referee BS: own checker for PROOF.txt Theorem A.  Written from definitions only.
import sys, itertools

def edges_of(lab_edges):  # list of (label,label)
    return lab_edges

def graceful(E, m):
    return sorted(abs(a-b) for a,b in E)==list(range(1,m+1))

def removable_leaf(E, x):
    """E: list of (label,label) with labels 0..m; x a leaf label. Lemma IC form:
    brackets strictly over x are exactly those longer than x's own."""
    own=None
    for a,b in E:
        if x in (a,b): own=abs(a-b)
    for a,b in E:
        lo,hi=min(a,b),max(a,b)
        if x in (a,b): continue
        over = lo<x<hi
        if over != ((hi-lo)>own): return False
    return True

def deg_of(E):
    d={}
    for a,b in E:
        d[a]=d.get(a,0)+1; d[b]=d.get(b,0)+1
    return d

def remove(E, x):
    E2=[]
    for a,b in E:
        if x in (a,b): continue
        E2.append((a-(a>x), b-(b>x)))
    return E2

def is_star0(E):
    # all brackets from label 0, i.e. nested chain -> by Lemma IC(iii) buildable
    return all(min(a,b)==0 for a,b in E)

def nested(E):
    br=sorted((min(a,b),max(a,b)) for a,b in E)
    br.sort(key=lambda t:t[1]-t[0])
    return all(br[i][0]>=br[i+1][0] and br[i][1]<=br[i+1][1] for i in range(len(br)-1))

def buildable_search(E, limit=10**6):
    """exhaustive DFS: placement buildable iff nested or some removable leaf removal is buildable."""
    seen={}
    def rec(E):
        key=tuple(sorted((min(a,b),max(a,b)) for a,b in E))
        if key in seen: return seen[key]
        if len(E)<=1 or nested(E): seen[key]=True; return True
        d=deg_of(E); res=False
        for x,dx in d.items():
            if dx==1 and removable_leaf(E,x):
                if rec(remove(E,x)): res=True; break
        seen[key]=res; return res
    return rec(E)

# ---- the PROOF's labelling, built from the text of section 2 ----
def labelling(s,p):
    k=2*p+1; m=(s+1)*k+1
    E=[]; names={}
    # vertices by label; c=0
    for b in range(1,p+1): E.append((0,b))           # B_b at b
    for tau in range(1,p+2): E.append((0,m-p-2+tau)) # T_tau
    E.append((0,m))                                  # centre leaf
    lab_of_T=lambda tau: m-p-2+tau
    lab_of_B=lambda b: b
    kinds={}
    for j in range(s):
        for t in range(1,k+1):
            i=j*k+t; lab=p+i
            if t<=p+1: par=lab_of_T(p+2-t); kinds[lab]='T'
            else: par=lab_of_B(k+1-t); kinds[lab]='B'
            E.append((par,lab))
    return E,m,kinds

def check_labelling(s,p,full=True):
    E,m,kinds=labelling(s,p); k=2*p+1
    assert len(E)==m, ('edgecount',len(E),m)
    labs=sorted(set([a for e in E for a in e]))
    assert labs==list(range(m+1)),'labels'
    assert graceful(E,m),'not graceful'
    # tree shape F(1,s,k)
    d=deg_of(E)
    assert d[0]==k+1
    nbrs=[b for a,b in E if a==0]
    assert sorted(d[v] for v in nbrs)==[1]+[s+1]*k
    assert sum(1 for v in d if d[v]==1)==1+s*k
    # connectivity/acyclic: m edges, m+1 vertices, check connected
    adj={}
    for a,b in E: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for w in adj[u]:
            if w not in seen: seen.add(w); st.append(w)
    assert len(seen)==m+1,'disconnected'
    # (i),(ii) and chain condition, from definitions
    band=[l for l in range(p+1,m-(p+2)+1)]
    length={}
    for a,b in E:
        if a!=0: length[b]=b-a if b>a else None
    # leaf bracket lengths
    L={}
    for a,b in E:
        if a!=0: L[max(a,b)] = abs(a-b) if kinds.get(max(a,b))=='T' else abs(a-b)
    # for T-leaf: leaf is the smaller label (band) ; for B leaf the larger label
    for a,b in E:
        if a==0: continue
        leaf = b
        assert leaf in kinds
    Bl=[l for l in band if kinds[l]=='B']; Tl=[l for l in band if kinds[l]=='T']
    ln={}
    for a,b in E:
        if a==0: continue
        leaf = b
        ln[leaf]=abs(a-b)
    assert all(ln[Bl[i]]<ln[Bl[i+1]] for i in range(len(Bl)-1)),'(i)'
    assert all(ln[Tl[i]]>ln[Tl[i+1]] for i in range(len(Tl)-1)),'(ii)'
    # I(v) by definition: T-leaves w where P(v|w) fails: (w passes over v) != (r_w>r_v)
    def passes(w,v):
        # bracket of leaf w passes strictly over v
        for a,b in E:
            if a==0: continue
            leaf = b
            if leaf==w: return min(a,b)<v<max(a,b)
    I={}
    for v in Bl:
        I[v]=frozenset(w for w in Tl if passes(w,v)!=(ln[w]>ln[v]))
    sets=sorted(I.values(),key=len)
    assert all(sets[i]<=sets[i+1] for i in range(len(sets)-1)),'chain fails'
    # peel in the order of the proof, validating every removal by definition
    order=[]
    done=set()
    for v in sorted(Bl,key=lambda v:len(I[v])):
        for w in sorted(I[v]-done,key=lambda w:-ln[w]):  # any order within a block
            order.append(w); done.add(w)
        order.append(v)
    for w in Tl:
        if w not in done: order.append(w)
    cur=list(E); curlab=list(range(m+1))
    # track by original labels: map original->current
    cmap={l:l for l in range(m+1)}
    for x in order:
        xl=cmap[x]
        assert removable_leaf(cur,xl),('not removable',x)
        cur=remove(cur,xl)
        for l in list(cmap):
            if l==x: del cmap[l]
            elif cmap[l]>xl: cmap[l]-=1
    assert graceful(cur,len(cur))
    assert is_star0(cur) and nested(cur)
    return True

if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='band':
        smax=int(sys.argv[2]); pmax=int(sys.argv[3])
        for s in range(1,smax+1):
            for p in range(0,pmax+1):
                check_labelling(s,p)
        print('band labelling OK, s<=%d, k=2p+1<=%d'%(smax,2*pmax+1))
