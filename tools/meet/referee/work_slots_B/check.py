"""Referee B, checks from the definitions; shares nothing with src/slots.
 1 balance sum on every alpha-labelling (per-tree backtracking) of every free tree to NM nodes (9 is quick), both roles of the sides,
   and against slotsets.cpp's masks;  2 Lemma 2 on all branches;  3 crowd family;  4 joining rule for marked sets;
 5 the 'all degrees odd' remark;  6 trees with no line; paths."""
import networkx as nx, sys, itertools, random
from collections import defaultdict
from networkx.generators.nonisomorphic_trees import nonisomorphic_trees
SC=sys.argv[1]; NM=int(sys.argv[2])
def alphas(T):
    """all lines with a gap: dict node -> (side, place); side 0 = colour class of node 0. longest arc first, tree kept as forest of placed nodes"""
    n=T.number_of_nodes(); col=nx.bipartite.color(T) if n>1 else {0:0}
    if n==1: yield {0:(0,0)}; return
    cnt=[sum(1 for v in T if col[v]==c) for c in (0,1)]
    for v0 in T:
        pass
    E=list(T.edges()); pos={}; used=[{},{}]; ue=set()
    def put(v,p):
        c=col[v]
        if v in pos: return 0 if pos[v]==p else -1
        if p in used[c] or not 0<=p<cnt[c]: return -1
        pos[v]=p; used[c][p]=v; return 1
    def rem(v): used[col[v]].pop(pos.pop(v))
    def rec(s):
        if s==n-1:
            yield {v:(col[v],pos[v]) for v in T}; return
        for e in E:
            if e in ue: continue
            a,b=e if col[e[0]]==0 else e[::-1]
            if a in pos and b in pos:
                rng=[pos[a]] if pos[a]+pos[b]==s else []
            elif a in pos: rng=[pos[a]]
            elif b in pos: rng=[s-pos[b]]
            else: rng=range(max(0,s-cnt[1]+1),min(cnt[0]-1,s)+1)
            for i in rng:
                r1=put(a,i)
                if r1<0: continue
                r2=put(b,s-i)
                if r2>=0:
                    ue.add(e); yield from rec(s+1); ue.discard(e)
                    if r2: rem(b)
                if r1: rem(a)
    yield from rec(0)
def rstr(T,v,p=None): return "("+"".join(sorted((rstr(T,c,v) for c in T[v] if c!=p),reverse=True))+")"
def norm(s):
    st=[[]]
    for ch in s:
        if ch=="(": st.append([])
        else: x=st.pop(); st[-1].append("("+"".join(sorted(x,reverse=True))+")")
    return st[0][0]
def graceful(lab,E):
    return sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,len(E)+1))
def label(L,n):
    f=sum(1 for v in L if L[v][0]==0); return {v:(p if c==0 else n-1-p) for v,(c,p) in L.items()}
mask={}
for n in range(1,15):
    for l in open(f"{SC}/all_{n}.txt"):
        s,f,S,b=l.split(); mask[norm(s)]=(n,int(f),int(S,16),int(b,16))
def off_alone(lab,E,y):
    k=lab[y]; r={v:(x if x<k else x-1) for v,x in lab.items() if v!=y}
    return graceful(r,[e for e in E if y not in e])
# 1, 6
tot=0; nol={}
for n in range(1,NM+1):
    S=defaultdict(int); seen=0; trees=[nx.empty_graph(1)] if n==1 else ([nx.path_graph(2)] if n==2 else list(nonisomorphic_trees(n)))
    nol[n]=0
    for T in trees:
        E=list(T.edges()); c=0; names={v:rstr(T,v) for v in T}
        for L in alphas(T):
            c+=1; lab=label(L,n); assert graceful(lab,E)
            sz=[sum(1 for v in L if L[v][0]==q) for q in (0,1)]
            t=sum((T.degree(v)-1)*(2*p-(sz[q]-1)) for v,(q,p) in L.items() if T.degree(v)>=2)
            assert t==0,(E,L)
            for v,(q,p) in L.items(): S[names[v]]|=1<<p
        tot+=c; nol[n]+=(c==0)
        for v in T: S[names[v]]|=0
    bad=sum(1 for k in S if mask[k][2]!=S[k]); cnt=sum(1 for k in mask if mask[k][0]==n)
    print(n,"trees",len(trees),"no line",nol[n],"branches",len(S),cnt,"disagree with C++",bad,flush=True)
print("lines with balance checked",tot)
# 2
w=c2=0
for s,(n,f,S,b) in mask.items():
    if n==14: continue
    t="("+s+")"; n2,f2,S2,_=mask[t]; c2+=1
    if (S2&1)!=(S&1) or (S2>>(f2-1)&1)!=(S2&1): w+=1
print("Lemma 2: tested",c2,"wrong",w)
# inversion symmetry
print("asymmetric sets",sum(1 for n,f,S,b in mask.values() if any((S>>i&1)!=(S>>(f-1-i)&1) for i in range(f))))
for L in range(1,8):
    s=norm("(()("+"()"*L+"(())))"); n,f,S,b=mask[s]; print("crowd L",L,"n",n,"f",f,"S",[i for i in range(f) if S>>i&1],"balance",[i for i in range(f) if b>>i&1])
# 5
bad=set()
for s,(n,f,S,b) in mask.items():
    pass
ob=0;tr=0
for n in range(4,NM+1,2):
    for T in nonisomorphic_trees(n):
        if all(d%2 for _,d in T.degree()):
            tr+=1; ob+=mask[norm(rstr(T,0))][3]==0
print("trees with all degrees odd",tr,"forbidden by balance",ob)
par=0;emp=0;df=0
for n in range(3,NM+2):
    if n>14: break
    for T in nonisomorphic_trees(n):
        col=nx.bipartite.color(T); cl=[{T.degree(v)%2 for v in T if col[v]==c} for c in (0,1)]
        pp=False
        if all(len(x)==1 for x in cl) and cl[0]!=cl[1]:
            odd=0 if cl[0]=={1} else 1; m=sum(1 for v in T if col[v]==odd)
            pp=(m*(m-1)//2)%2!=(n*(n-1)//2)%2
        e=mask[norm(rstr(T,0))][3]==0
        par+=pp;emp+=e;df+=pp!=e
        if pp!=e: print("  balance-empty but not parity property" if e else "  parity but not empty",n,sorted(d for _,d in T.degree()),rstr(T,0))
print("parity property",par,"balance-empty",emp,"differ",df)
# paths
for n in range(2,15):
    P=nx.path_graph(n)
    for v in range((n+1)//2):
        _,f,S,b=mask[norm(rstr(P,v))]
        if S!=(1<<f)-1: print("path n",n,"node",v+1,"f",f,"S",[i for i in range(f) if S>>i&1],"balance",[i for i in range(f) if b>>i&1])
# 4 joining
def lines(T,root):
    out=[]
    col=nx.bipartite.color(T) if len(T)>1 else {0:0}
    for L in alphas(T):
        q=L[root][0]; out.append({v:(0 if c==q else 1,p) for v,(c,p) in L.items()})
    return out
br=[]
for n in range(1,8):
    for T in ([nx.empty_graph(1)] if n==1 else [nx.path_graph(2)] if n==2 else nonisomorphic_trees(n)):
        seen=set()
        for v in T:
            k=rstr(T,v)
            if k in seen: continue
            seen.add(k); br.append((T,v,lines(T,v)))
import collections
J=lt=wr=w0=0; joinedbad=0; cases=collections.Counter(); random.seed(5)
for (X,b,LX) in br:
    for (C,c,LC) in br:
        nX,nC=len(X),len(C)
        if nX+nC>10: continue
        for lx in LX:
            fX=sum(1 for v in lx if lx[v][0]==0); d=fX-1-lx[b][1]
            for lc in LC:
                if lc[c][1]!=d: continue
                gX=nX-fX; n=nX+nC
                L={("X",v):q for v,q in lx.items()}
                for v,(q,p) in lc.items(): L[("C",v)]=(1,gX+p) if q==0 else (0,fX+p)
                E=[(("X",u),("X",v)) for u,v in X.edges()]+[(("C",u),("C",v)) for u,v in C.edges()]+[(("X",b),("C",c))]
                lab=label(L,n); J+=1
                if not graceful(lab,E) or sorted(lab.values())!=list(range(n)): joinedbad+=1; continue
                deg=collections.Counter(x for e in E for x in e)
                labX=label(lx,nX); labC=label(lc,nC)
                for y in L:
                    if deg[y]!=1: continue
                    lt+=1; got=off_alone(lab,E,y)
                    if y[0]=="X":
                        own=True if nX==1 else off_alone(labX,list(X.edges()),y[1])
                        q,p=lx[y[1]]; ok=own and not (q==0 and p>lx[b][1])
                    else:
                        own=True if nC==1 else off_alone(labC,list(C.edges()),y[1])
                        q,p=lc[y[1]]; ok=own and not (q==0 and p<lc[c][1])
                    cases[(y[0],q,got)]+=1; wr+=ok!=got
print("joined lines",J,"not graceful",joinedbad,"leaves tested",lt,"rule wrong",wr,dict(cases))
