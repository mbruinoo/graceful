"""Section 2: a rooted tree of s nodes gets distinct labels in [0, LAM*s], root 0,
positive labels = edge lengths (as sets).  Built exactly as in the proof, true constants."""
import random, sys
from collections import defaultdict
LAM = 10**4 * 2**120
DD = 2**64

def seed(ch, root, rng):
    """ch: children lists. returns labels"""
    order=[root]
    for v in order: order.extend(ch[v])
    s=len(order); F=2**120*s
    ht={}
    for v in reversed(order): ht[v]=1+max((ht[c] for c in ch[v]),default=-1)
    lab={root:0}
    byodd=defaultdict(list)       # odd part -> exponents of the free entries
    def ok(vals):
        new=[]
        for x in vals:
            if x<=0: return False
            e=(x&-x).bit_length()-1; o=x>>e
            if any(abs(e-f)<=64 for f in byodd.get(o,())): return False
            if any(o==oo and abs(e-f)<=64 for oo,f in new): return False
            new.append((o,e))
        for o,e in new: byodd[o].append(e)
        return True
    def pick(lo,hi,step,forms):
        for _ in range(1000):
            x=rng.randrange(lo//step+1,(hi-1)//step+1)*step
            v=forms(x)
            if v is not None and ok(v): return x
        raise RuntimeError("no choice")
    marked={root}
    def forest(v):                # label everything unmarked below v
        todo=[(v,1)]
        while todo:
            u,b=todo.pop(); h=lab[u]
            kids=[c for c in ch[u] if c not in marked]
            if not kids: continue
            assert b<=41
            if len(kids)%2:
                c=kids.pop(); assert h%2==0; lab[c]=h//2; todo.append((c,b+1))
            st=DD>>b
            for i in range(0,len(kids),2):
                assert h%st==0
                y=pick(h//3,2*h//3,st,lambda y:[y,h-y])
                lab[kids[i]]=y; lab[kids[i+1]]=h-y
                todo+= [(kids[i],b+1),(kids[i+1],b+1)]
    marked.update(ch[root])
    if ht[root]<17:
        for c in ch[root]: lab[c]=pick(2*F,3*F,DD,lambda y:[y])
        for c in ch[root]: forest(c)
        return lab,s,0
    p=[root]
    for _ in range(3): p.append(max(ch[p[-1]],key=lambda c:ht[c]))
    a1,a2,a3=p[1:4]; marked|={a1,a2,a3}
    paths=[]
    def take(v):                  # longest unmarked downward path from v
        C=[c for c in ch[v] if c not in marked and ht[c]>=13]
        if not C: return None
        P=[max(C,key=lambda c:ht[c])]
        while len(P)<14: P.append(max(ch[P[-1]],key=lambda c:ht[c]))
        return P
    stack=[a3]+[v for v in marked if v not in(root,a3)]
    i=0
    while i<len(stack):
        v=stack[i]; P=take(v)
        if P is None: i+=1; continue
        paths.append((v,P)); marked.update(P); stack.extend(P)
    assert paths[0][0]==a3
    while len(paths)%3!=1:
        v,P=paths.pop(); marked-=set(P)
    l=len(paths)
    def w_of(P):
        t=0; st=list(P)
        while st:
            u=st.pop(); t+=1
            st+= [c for c in ch[u] if c not in marked]
        return t
    idx=sorted(range(l),key=lambda i:w_of(paths[i][1]))
    suf={j+1:paths[idx[j]][1][7:] for j in range(l)}     # suffix number -> 7 nodes
    H0=10**4*F; lab[a1]=H0; assert ok([H0])
    x1=pick(2*F,3*F,DD,lambda x:[x,H0-x,H0-2*x])
    lab[a2]=x1; lab[a3]=H0-x1; lab[suf[1][0]]=H0-2*x1
    debt={1:x1}
    for i in range(1,(l-1)//3+1):
        Q=suf[i]; h=lab[Q[0]]; pos=1
        for j in (3*i-1,3*i,3*i+1):
            x=pick(2*i*F//l,3*i*F//l,DD,lambda x:[x,h-x,h-2*x])
            lab[Q[pos]]=x; lab[Q[pos+1]]=h-x; lab[suf[j][0]]=h-2*x
            assert h-2*x>9970*F
            debt[j]=x; forest(Q[pos]); h-=x; pos+=2
    for i in range((l-1)//3+1,l+1):
        Q=suf[i]; h=lab[Q[0]]
        for pos in (1,4):
            x=pick(2*F,3*F,DD,lambda x:[x,h-x,h-2*x])
            lab[Q[pos]]=x; lab[Q[pos+1]]=h-x; lab[Q[pos+2]]=h-2*x; h-=2*x
    for c in ch[root]:
        if c not in lab: lab[c]=pick(2*F,3*F,DD,lambda y:[y])
    ds=dict(debt); own={}         # debts: avoid d = label of the start; first path last
    for i in list(range(1,l))+[0]:
        v=paths[i][0]
        j=next(j for j in ds if lab.get(v)!=ds[j]); own[i]=ds.pop(j)
    for i in range(l):
        v,P=paths[i]; p0=lab[v]; d=own[i]; H=lab[P[7]]; e=1 if p0<=5000*F else -1
        assert p0>0 and p0!=d
        def forms(vv):
            t=vv+d; A=p0+e*t; B=A+e*vv; x=B+e*t
            if (x-H)%(2*DD): return None
            assert F<min(vv,t,A,B) and 1600*F<x<8400*F
            return [vv,t,A,B,x,(H+x)//2,(H-x)//2]
        vv=pick(1000*F,1100*F,DD,forms)
        t=vv+d; A=p0+e*t; B=A+e*vv; x=B+e*t
        seq=[A,B,vv,t,x] if e==1 else [t,vv,A,B,x]
        for u,z in zip(P,seq+[(H+x)//2,(H-x)//2]): lab[u]=z
    for v in list(marked):
        if v!=root and any(c not in lab for c in ch[v]): forest(v)
    return lab,s,l

def check(ch,lab,s):
    L=list(lab.values()); assert len(L)==s==len(set(L)) and min(L)==0 and max(L)<=LAM*s
    E=[abs(lab[v]-lab[c]) for v in lab for c in ch[v]]
    assert sorted(E)==sorted(x for x in L if x)

def rtree(n,kind,rng):
    ch=[[] for _ in range(n)]
    for v in range(1,n):
        if kind=='path': p=v-1
        elif kind=='deep': p=rng.randrange(max(0,v-3),v)
        elif kind=='mid': p=rng.randrange(max(0,v-30),v)
        elif kind=='spider': p=v-1 if (v%40!=1) else 0
        elif kind=='comb': p=v-1 if v<=n//2 else v-n//2
        elif kind=='combs': p=v-20 if v>20 and rng.random()<.9 else rng.randrange(v)
        else: p=rng.randrange(v)
        ch[p].append(v)
    return ch
if __name__=='__main__':
    rng=random.Random(1); c=0; m=0
    for kind in ('path','deep','mid','spider','comb','combs','rec'):
        for n in list(range(1,80,3))+[200,501,1002,3003]:
            ch=rtree(n,kind,rng); lab,s,l=seed(ch,0,rng); check(ch,lab,s); c+=1; m=max(m,l)
    print("seed:",c,"rooted trees (up to 3003 nodes,",m,"paths) labelled as in Lemma 1, all correct")
