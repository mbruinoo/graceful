"""Checks for ALLTREES.md, from the definitions. python3 check_all.py  (about a minute)
1. few inner nodes: random trees with at most n/k (sums) or n/k - 2 (differences) inner nodes, labelled by the rule of section 2.
2. taking off k leaves at one node: a good labelling of the small tree gives one of the big tree.
3. the numbers of section 3: inner nodes after the rounds against n/k, for k = 2..64 and many sizes.
4. controls that must fail."""
import random, itertools
from math import log
from collections import Counter
random.seed(5)
def group(ds): return list(itertools.product(*map(range,ds)))
def add(a,b,ds): return tuple((x+y)%d for x,y,d in zip(a,b,ds))
def neg(a,ds): return tuple((-x)%d for x,d in zip(a,ds))
def flat(c,G): v=[c[g] for g in G]; return max(v)-min(v)<=1
def bushy(i,n):
    """i inner nodes, n nodes: random tree on i nodes, every inner node of degree < 2 gets leaves first"""
    p=[None]+[random.randrange(j) for j in range(1,i)]
    deg=[0]*i
    for j in range(1,i): deg[j]+=1; deg[p[j]]+=1
    need=[v for v in range(i) for _ in range(max(0,2-deg[v]))]
    if len(need)>n-i: return None
    hot=random.sample(range(i),max(1,i//4))
    att=need+[random.choice(hot) if random.random()<.8 else random.randrange(i) for _ in range(n-i-len(need))]
    return p+att
def sums_label(p,i,ds):
    G=group(ds); n=len(p); k=len(G); zero=G[0]
    N={g:n//k+(j<n%k) for j,g in enumerate(G)}           # zero is first, so it has the larger count
    left=dict(N); left[zero]-=i
    if left[zero]<0: return None
    lab=[zero]*i; pool=[g for g in G for _ in range(left[g])]; random.shuffle(pool); return lab+pool
def ok_sums(p,x,ds):
    G=group(ds); return flat(Counter(x),G) and flat(Counter(add(x[v],x[p[v]],ds) for v in range(1,len(p))),G)
def colour(p):
    c=[0]*len(p)
    for v in range(1,len(p)): c[v]=1-c[p[v]]
    return c
def ok_diff(p,x,k,c):
    n=len(p); want=Counter(j%k for j in range(n)); wantE=Counter(j%k for j in range(1,n))
    E=Counter(((x[v]-x[p[v]]) if c[v]==0 else (x[p[v]]-x[v]))%k for v in range(1,n))     # colour 0 = top
    return Counter(x)==want and E==wantE
def diff_label(p,i,k):
    n=len(p); c=colour(p); L=[v for v in range(i,n)]
    if sum(c[v]==0 for v in L)*2<len(L): c=[1-t for t in c]
    bot=[v for v in L if c[v]==1]; top=[v for v in L if c[v]==0]
    left=[n//k+(r<n%k) for r in range(k)]; left[0]-=i
    if left[0]<0: return None
    x=[0]*n; b=len(bot); use=[]
    if k>2:
        if b%2: use.append(0); left[0]-=1
        while len(use)<b:                                  # a pair r, -r with the most room
            r=max(range(1,(k+1)//2),key=lambda r:min(left[r],left[k-r]))
            use+=[r,k-r]; left[r]-=1; left[k-r]-=1
    else:
        for _ in range(b): r=max(range(k),key=lambda r:left[r]); use.append(r); left[r]-=1
    if min(left)<0: return None
    pool=[r for r in range(k) for _ in range(left[r])]
    random.shuffle(use); random.shuffle(pool)
    for v,r in zip(bot,use): x[v]=r
    for v,r in zip(top,pool): x[v]=r
    return x,c
groups=[(2,),(3,),(4,),(5,),(6,),(8,),(2,2),(2,2,2),(4,2),(3,3),(11,),(2,2,3)]
done=bad=0
for ds in groups:
    k=len(group(ds))
    for _ in range(60):
        n=random.randrange(12*k,60*k); i=random.randrange(1,n//k+1); p=bushy(i,n)
        if p is None: continue
        done+=1; bad+=not ok_sums(p,sums_label(p,i,ds),ds)
print('sums, few inner nodes:',done,'trees,',bad,'wrong'); tot=bad
done=bad=0
for k in range(2,14):
    for _ in range(80):
        n=random.randrange(12*k,60*k); i=random.randrange(1,n//k-1); p=bushy(i,n)
        if p is None: continue
        r=diff_label(p,i,k); done+=1; bad+=(r is None) or not ok_diff(p,r[0],k,r[1])
print('differences, few inner nodes:',done,'trees,',bad,'wrong'); tot+=bad
done=bad=0
for ds in groups:
    G=group(ds); k=len(G)
    for _ in range(30):
        n=random.randrange(12*k,30*k); i=random.randrange(1,n//k+1); p=bushy(i,n)
        if p is None: continue
        x=sums_label(p,i,ds)
        for _ in range(5): v=random.randrange(len(p)); p=p+[v]*k; x=x+random.sample(G,k)
        done+=1; bad+=not ok_sums(p,x,ds)
print('k leaves hung on one node, five times (sums):',done,'trees,',bad,'wrong'); tot+=bad
done=bad=0
for k in range(2,14):
    for _ in range(30):
        n=random.randrange(12*k,30*k); i=random.randrange(1,n//k-1); p=bushy(i,n)
        if p is None: continue
        r=diff_label(p,i,k); x,c=r
        for _ in range(5): v=random.randrange(len(p)); p=p+[v]*k; x=x+random.sample(range(k),k); c=c+[1-c[v]]*k
        done+=1; bad+=not ok_diff(p,x,k,c)
print('the same (differences):',done,'trees,',bad,'wrong'); tot+=bad
bad=0; cells=0
for k in range(2,65):
    g=int(log(k,2)); C=144*k*log(8*k*k)
    K=max(5e4*k*log(32*k*k),576*g*k*log(16*g*k*k),2*k*C)
    for e in range(0,400):
        m=(2*k+2)*K*1.05**e; cells+=1
        bad+=not (K+2+2*C*log(m/K) <= (m+1)/k-3)
print('section 3, k = 2..64, 400 sizes each:',cells,'cells,',bad,'fail'); tot+=bad
# controls: inner nodes on 1 instead of 0; bottom leaves not in pairs
f1=t1=0
for _ in range(100):
    p=bushy(6,200); x=sums_label(p,6,(5,)); y=[(1,)]*6+x[6:]; t1+=1; f1+=not ok_sums(p,y,(5,))
f2=t2=0
for _ in range(100):
    p=bushy(6,200); x,c=diff_label(p,6,7); b=[v for v in range(6,200) if c[v]==1]; y=x[:]; t=[v for v in range(6,200) if c[v]==0 and x[v]==1]
    w=next((v for v in b if x[v]==2),None)
    if w is None or not t: continue
    y[w],y[t[0]]=y[t[0]],y[w]; t2+=1; f2+=not ok_diff(p,y,7,c)
print('controls: inner nodes on 1:',f1,'of',t1,'fail; one pair broken:',f2,'of',t2,'fail')
print('ALL PASSED' if tot==0 and f1==t1 and f2==t2 else 'PROBLEM')
