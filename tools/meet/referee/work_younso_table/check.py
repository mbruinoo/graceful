#!/usr/bin/env python3
"""Second program: shares nothing with gen.cpp but the file format.
python3 check.py table.txt [K]
1. Tests every row from the definition in section 2 of hexagon:2611.01156v1 (edges rebuilt, classes by walking).
2. Closure two ways, blocks of length <= K: (A) the paper's records (last letters + last port sets); (B) its prefix-tree subsets.
3. Labels every word of length <= 7 and random long words (all bare, all C, ... included), and tests each labelling as a labelling.
4. 'optimistic' closure: rows whose search was cut short count as present; a word rejected even so has no parse in any table."""
import sys, random
from collections import deque, defaultdict
A="0LPC"; S=-1; F=-2
def tree(w,lc,rc):
    m=len(w); E=[(i,i+1) for i in range(m-1)]; n=m
    for i,c in enumerate(w):
        kids={"0":None,"L":0,"P":1,"C":2}[c]
        if kids is None: continue
        h=n; n+=1; E.append((i,h))
        for _ in range(kids): E.append((h,n)); n+=1
    if lc: E.append((0,n)); n+=1
    if rc: E.append((m-1,n)); n+=1
    return n,E
def classes(n,E):
    adj=[[] for _ in range(n)]
    for u,v in E: adj[u].append(v); adj[v].append(u)
    c=[None]*n; c[0]=0; st=[0]
    while st:
        u=st.pop()
        for v in adj[u]:
            if c[v] is None: c[v]=1-c[u]; st.append(v)
    assert None not in c and len(E)==n-1
    return c
def rowok(w,a,b,f):
    n,E=tree(w,a==S,b==F); t=len(w)-1
    if len(f)!=n: return False
    if a==S:
        if sorted(f)!=list(range(n)) or sorted(abs(f[u]-f[v]) for u,v in E)!=list(range(1,n)): return False
        return b==F or f[t] in (b,n-1-b)
    c=classes(n,E)
    for x in (0,1):
        if sorted(f[v] for v in range(n) if c[v]==x)!=list(range(c.count(x))): return False
    if sorted(f[u]+f[v] for u,v in E)!=list(range(n-1)) or f[0]!=a: return False
    return b==F or f[t]==c.count(c[t])-1-b
def close_records(R,K):
    start=("",(frozenset([S]),)); prev={start:None}; q=deque([start])
    while q:
        st=q.popleft(); suf,h=st
        for x in A:
            w=suf+x; U=set()
            for l in range(1,min(K,len(w))+1):
                r=R.get(w[-l:])
                if r and l<=len(h):
                    for a in h[l-1]: U|=r.get(a,set())
            if F not in U and 0 not in U:
                word=x; y=st
                while prev[y]: y,z=prev[y]; word=z+word
                return False,word,len(prev)
            ns=(w[-(K-1):] if K>1 else "",(frozenset(U-{F}),)+h[:K-1])
            if ns not in prev: prev[ns]=(st,x); q.append(ns)
    return True,None,len(prev)
def close_trie(R,K):
    done={}; inner=set()       # (source, prefix) nodes
    for w,r in R.items():
        if len(w)>K: continue
        for a,bs in r.items():
            done[(a,w)]=bs
            for i in range(len(w)): inner.add((a,w[:i]))
    s0=frozenset([(S,"")]); prev={s0:None}; q=deque([s0])
    while q:
        s=q.popleft()
        for x in A:
            U=set(); new=set()
            for a,p in s:
                nd=(a,p+x); U|=done.get(nd,set())
                if nd in inner: new.add(nd)
            if F not in U and 0 not in U:
                word=x; y=s
                while prev[y]: y,z=prev[y]; word=z+word
                return False,word,len(prev)
            for b in U:
                if b!=F and (b,"") in inner: new.add((b,""))
            new=frozenset(new)
            if new not in prev: prev[new]=(s,x); q.append(new)
    return True,None,len(prev)
def label(w,rows,K,alpha=False):  # alpha: start rows are alpha; turn the old labels round by the SIDE of the exit (its label may be the middle one)
    m=len(w); best=[{} for _ in range(m+1)]; best[0][S]=None; end=None
    for j in range(1,m+1):
        for l in range(1,min(K,j)+1):
            for a in best[j-l]:
                if a==F: continue
                for b,f in rows.get((w[j-l:j],a),{}).items():
                    if b==F and j<m: continue
                    best[j].setdefault(b,(j-l,a,f))
    b=F if F in best[m] else 0
    if b not in best[m]: return None
    chain=[]; j=m; bb=b
    while j: i,a,f=best[j][bb]; chain.append((i,j,a,bb,f)); j,bb=i,a
    chain.reverse(); lab={}; I=0       # nodes named (spine index, k) or 'l','r'
    for i,j,a,bb,f in chain:
        n,E=tree(w[i:j],a==S,bb==F); names=[(k,0) for k in range(i,j)]
        for k in range(i,j):
            for z in range({"0":0,"L":1,"P":2,"C":3}[w[k]]): names.append((k,z+1))
        if a==S: names.append("l")
        if bb==F: names.append("r")
        if a==S:
            lab=dict(zip(names,f)); I=n; k=classes(n,E).count(1); low={v for v in lab if lab[v]<k}
        else:
            e=(i-1,0)
            if (e not in low) if alpha else lab[e]!=a: lab={v:I-1-x for v,x in lab.items()}; low=set(lab)-low
            assert lab[e]==a
            c=classes(n,E); k=c.count(1); lab={v:x+k for v,x in lab.items()}
            for v,name in enumerate(names): lab[name]=k+I+f[v] if c[v]==0 else k-1-f[v]
            low|={name for v,name in enumerate(names) if c[v]==1}; I+=n
    if b==0:
        e=(m-1,0)
        if (e not in low) if alpha else lab[e]!=0: lab={v:I-1-x for v,x in lab.items()}
        assert lab[e]==0
        lab["r"]=I; I+=1
    # test from the definition of a graceful labelling
    E=[((k,0),(k+1,0)) for k in range(m-1)]+[("l",(0,0)),((m-1,0),"r")]
    for k,ch in enumerate(w):
        if ch!="0": E.append(((k,0),(k,1)))
        if ch in "PC": E.append(((k,1),(k,2)))
        if ch=="C": E.append(((k,1),(k,3)))
    N=len(E)+1
    assert sorted(lab.values())==list(range(N)) and len(lab)==N
    assert sorted(abs(lab[u]-lab[v]) for u,v in E)==list(range(1,N))
    return lab
def main():
    K=int(sys.argv[2]) if len(sys.argv)>2 else 6
    R=defaultdict(dict); O=defaultdict(dict); rows=defaultdict(dict); n=bad=cut=0
    for line in open(sys.argv[1]):
        p=line.split(); w,a,b,st=p[0],int(p[1]),int(p[2]),int(p[3])
        if len(w)>K: continue
        if st==1:
            f=list(map(int,p[4:])); n+=1
            if not rowok(w,a,b,f): bad+=1; continue
            R[w].setdefault(a,set()).add(b); rows[(w,a)][b]=f
        if st==-1: cut+=1
        if st: O[w].setdefault(a,set()).add(b)
    print(f"rows {n}, wrong {bad}, undecided {cut}")
    for k in range(1,K+1):
        r=close_records(R,k); o=close_records(O,k); t=close_trie(R,k)
        print(f"max length {k}: rows {sum(len(b) for w in R if len(w)<=k for b in R[w].values())} records {r} subsets {t} optimistic {o[:2]}",flush=True)
    if not r[0]: return
    import itertools
    c=0
    for m in range(1,8):
        for w in itertools.product(A,repeat=m): assert label("".join(w),rows,K); c+=1
    print("every word of length 1..7 labelled and tested:",c)
    rnd=random.Random(7); c=0; big=0
    words=["".join(p)*k for p in [("0",),("L",),("P",),("C",),("0","C"),("0","P"),("C","L"),("0","0","0","C"),("L","L","C","L","0")] for k in (20,57,200)]
    for _ in range(3000):
        wt=[rnd.random()**3+.001 for _ in A]; words.append("".join(rnd.choices(A,wt,k=rnd.randint(8,120))))
    for w in words: big=max(big,len(label(w,rows,K))); c+=1
    print("long words labelled and tested:",c,"largest nodes",big)
if __name__=="__main__": main()
