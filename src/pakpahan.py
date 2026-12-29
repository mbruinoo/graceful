# Pakpahan, Mursidah, Novitasari, Sugeng, AIP Conf. Proc. 1862, 030121 (2017): Algorithm 2 as printed,
# except that in step 7 the odd levels run r1+r3+1, r1+r3+2, ... (the printed upper end is a misprint).
# python3 src/pakpahan.py   (about 30 s). Results in notes/literature_long_arms_29dec.md.
import random, itertools
# caterpillar = list of leaf counts along the spine, spine[0] is the node joined to v
def cats(maxm):
    out=[]
    def rec(c,m):
        if len(c)==1 or (c[0]>=1 and c[-1]>=1): out.append(tuple(c))
        for l in range(0,maxm-m):
            if c[0]>=1: rec(c+[l], m+1+l)
    for l in range(0,maxm): rec([l],1+l)
    return out
def build(c):
    levels={}; edges=[]; n=0; spine=[]
    def add(lv,isspine):
        nonlocal n
        levels.setdefault(lv,[]).append((isspine,n)); n+=1; return n-1
    prev=None
    for j,l in enumerate(c):
        s=add(j+1,True)
        if prev is not None: edges.append((prev,s))
        for _ in range(l): edges.append((s,add(j+2,False)))
        prev=s
    return n,edges,levels
def seq(levels,bottomup,perm=None):
    res=[]
    for lv in sorted(levels,reverse=bottomup):
        row=sorted(levels[lv],key=lambda x:(not x[0]) if bottomup else x[0])
        if perm: row=row[:]; perm.shuffle(row)
        res+=[(lv,i) for _,i in row]
    return res
def label(T1,T2,T3,perm=None):
    A=[build(T) for T in (T1,T2,T3)]
    m=[a[0] for a in A]; r=[sum(len(v) for l,v in a[2].items() if l%2==0) for a in A]
    M=sum(m); r1,r2,r3=r; m1,m2,m3=m
    lab={'v':r1}; E=[]
    fix=[m2+m3+r1+1,m2+m3+r1,m2+m3+r1-1]
    spec=[ # (odd start, step), (even start, step), bottom-up
      ((M,-1),(0,1),True), ((r1+r3+1,1),(m2+r1+r3-1,-1),False), ((m2+m3+r1-2,-1),(r1+1,1),False)]
    for k,(n,edges,levels) in enumerate(A):
        o,e,bu=spec[k]; o=list(o); e=list(e)
        for lv,i in seq(levels,bu,perm):
            if lv==1: lab[k,i]=fix[k]; continue
            c=o if lv%2 else e
            lab[k,i]=c[0]; c[0]+=c[1]
        E+=[((k,a),(k,b)) for a,b in edges]+[('v',(k,0))]
    return lab,E,M,r
def graceful(lab,E,M):
    return sorted(lab.values())==list(range(M+1)) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,M+1))
def alpha(lab,E):
    return max(min(lab[a],lab[b]) for a,b in E) < min(max(lab[a],lab[b]) for a,b in E)

# Figure 3 of the paper, node by node: (spine label, leaf labels) along each arm
arms=((1,2,0,0,4),(0,1,3),(2,0,1,2,1))
fig=[[(26,[6]),(5,[27,28]),(29,[]),(4,[]),(30,[0,1,2,3])],[(25,[]),(19,[14]),(15,[16,17,18])],
     [(24,[8,9]),(10,[]),(23,[11]),(12,[21,22]),(20,[13])]]
lab,E,M,_=label(*arms)
for k,T in enumerate(arms):
    idx=0
    for l,want in zip(T,fig[k]):
        assert (lab[k,idx],sorted(lab[k,idx+1+t] for t in range(l)))==want; idx+=1+l
assert graceful(lab,E,M)
print("Figure 3 reproduced and graceful")
C=cats(7)
def pred(T1,T2,T3):
    m2=build(T2)[0]; n3,_,l3=build(T3)
    s3=sum(len(v) for lv,v in l3.items() if lv%2); d2=T2[0]+(len(T2)>1)
    return m2==1 or m2==s3+1+d2
tot=g=bad=al=albad=0; triples={}
for t in itertools.product(C,repeat=3):
    lab,E,M,r=label(*t); G=graceful(lab,E,M)
    tot+=1; g+=G; bad+= (G!=pred(*t))
    a=G and alpha(lab,E); al+=a; albad+=(G and (a!=(build(t[1])[0]==1)))
    k=tuple(sorted(t)); triples[k]=triples.get(k,False) or G
print(len(C),"arms;",tot,"ordered triples; graceful",g,"; condition wrong on",bad,"; alpha",al,"alpha-vs-(m2=1) wrong",albad)
print("unordered triples",len(triples),"some assignment graceful",sum(triples.values()))
print("smallest failing unordered:",sorted([k for k,v in triples.items() if not v],key=lambda k:sum(build(c)[0] for c in k))[:3])
# all within-level orders, small arms
S=cats(5); extra=0; tried=0
for t in itertools.product(S,repeat=3):
    if pred(*t): continue
    for s in range(150):
        lab,E,M,r=label(*t,perm=random.Random(s))
        if graceful(lab,E,M): extra+=1; break
    tried+=1
print("failing triples (arms<=5)",tried,"rescued by reordering inside levels",extra)
C=cats(7); memo={}
def zero(A,B):
    key=tuple(sorted((A,B)))
    if key in memo: return memo[key]
    n=1; adj=[[]]
    for T in key:
        k,E,_=build(T); adj+=[[] for _ in range(k)]
        for a,b in E+[]: adj[n+a].append(n+b); adj[n+b].append(n+a)
        adj[0].append(n); adj[n].append(0); n+=k
    N=n-1
    lab=[None]*n; used=[False]*n; lab[0]=0; used[0]=True
    def go(d):          # place the edge of length d
        if d==0: return True
        for u in range(n):
            if lab[u] is None: continue
            for x in (lab[u]+d,lab[u]-d):
                if not 0<=x<=N or used[x]: continue
                for w in adj[u]:
                    if lab[w] is None:
                        lab[w]=x; used[x]=True
                        # every other labelled neighbour must give a longer, i.e. impossible, edge
                        if sum(lab[z] is not None for z in adj[w])==1 and go(d-1): return True
                        lab[w]=None; used[x]=False
        return False
    memo[key]=go(N); return memo[key]
tr=sorted({tuple(sorted(t)) for t in itertools.product(C,repeat=3)})
bad=[t for t in tr if not any(zero(t[i],t[j]) for i,j in ((0,1),(0,2),(1,2)))]
print(len(tr),"unordered triples; without a pair taking 0 at v:",len(bad),bad[:5])
print("pairs tried",len(memo),"pairs with no graceful 0 at v",sum(not v for v in memo.values()),sorted(k for k,v in memo.items() if not v)[:6])
