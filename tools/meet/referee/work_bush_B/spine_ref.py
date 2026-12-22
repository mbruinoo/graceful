"""Referee's checker for Theorem 1, from the definitions only (shares nothing with src/blocks/check.py).
Reads a table written by src/blocks/spine.cpp.  usage: spine_ref.py TABLE [rings|replay|small N|grow COUNT SIZE SEED]
Table lines: 'R word s d labels' (piece with a throat, first spine node on slot s, last at depth d), 'C word s labels' (last piece)."""
import sys,random
def hang(par,base,s):
    """nodes of a bush in reading order; par gets the parent of each (None for the root)"""
    stack=[]
    for ch in s:
        if ch=='(':par.append(stack[-1] if stack else None);stack.append(len(par)-1)
        else:stack.pop()
def tree(bushes,word):
    par=[];spine=[]
    for a in word:
        r=len(par);hang(par,r,bushes[a])
        if spine:par[r]=spine[-1]
        spine.append(r)
    return par,spine
def is_graceful(par,lab):
    n=len(par);return sorted(lab)==list(range(n)) and sorted(abs(lab[i]-lab[q]) for i,q in enumerate(par) if q is not None)==list(range(1,n)) and par.count(None)==1
def load(f):
    R={};C={};S={}
    for line in open(f):
        t=line.split()
        if t[0] in 'RC' and len(t[0])==1:
            w=tuple(map(int,t[1].split(',')));v=list(map(int,t[2:]))
            if t[0]=='R':R.setdefault(w,{})[v[0],v[1]]=v[2:]
            else:C.setdefault(w,{})[v[0]]=v[1:]
        else:S[t[0]]=t[1:]
    return S,R,C
def rings(B,R,C):
    big=0
    for w,d in R.items():
        par,sp=tree(B,w);n=len(par);big=max(big,n)
        for (s,t),l in d.items():
            assert is_graceful(par,l) and l[sp[0]]==s
            br=[sorted((l[i],l[q])) for i,q in enumerate(par) if q is not None]
            g=max((a for a,b in br),default=0)+1;assert all(b>=g for a,b in br)     # throat: just before slot g
            assert s<g;e=l[sp[-1]];assert t==(g-1-e if e<g else e-g);d[s,t]=(l,g)
    for w,d in C.items():
        par,sp=tree(B,w)
        for s,l in d.items():assert is_graceful(par,l) and l[sp[0]]==s
    return big
def replay(S,B,R,C):
    """P(h): from depth set h every word of at least r letters can be finished.  Every word is followed until it lands (its depth set contains a home set
    and each tail of 1..r-1 letters can be finished from the cuts made so far) or closes on itself."""
    r=int(S['left'][0]);start=int(S['start'][0]);homes=[int(x) for x in S['home']];homes=[h for h in homes if not any(k!=h and k&h==k for k in homes)]
    ring={w:[(1<<s,1<<t) for s,t in d] for w,d in R.items()};last={}
    for D in (R,C):
        for w,d in D.items():last[w]=last.get(w,0)|sum({1<<(k[0] if isinstance(k,tuple) else k) for k in d})
    alive={w[:i] for w in last for i in range(len(w)+1)}
    def step(st,a):
        """st: set of (letters since the cut, depths at the cut)"""
        out=[];D=0;fin=False
        for w,M in st:
            u=w+(a,)
            if u in alive:
                out.append((u,M));fin|=bool(last.get(u,0)&M)
                for s,t in ring.get(u,()):
                    if s&M:D|=t
        if D:out.append(((),D))
        return frozenset(out),D,fin
    def tails(st,k):return k==0 or all((lambda x:x[2] and tails(x[0],k-1))(step(st,a)) for a in range(len(B)))
    cases=0;far=0
    for h in [start]+homes:
        todo=[(frozenset([((),h)]),0)];seen=set()
        while todo:
            st,k=todo.pop();k+=1
            for a in range(len(B)):
                nx,D,fin=step(st,a);cases+=1;far=max(far,k)
                assert fin or (h!=start and k<r),('cannot finish',h,k)
                if fin and any(g&D==g for g in homes) and tails(nx,r-1):continue
                assert k<400
                if nx not in seen:seen.add(nx);todo.append((nx,k))
    return r,homes,cases,far
def build(B,R,C,word,rnd):
    """slots of a whole tree.  Nested pieces: the open interval [lo,hi) shrinks from both sides"""
    n=len(word);mx=max(len(w) for D in (R,C) for w in D);cut=[{} for _ in range(n+1)];cut[0]={s:None for s in range(8)};end=[]
    for j in range(1,n+1):
        for i in range(max(0,j-mx),j):
            w=tuple(word[i:j])
            for (s,t) in R.get(w,()):
                if s in cut[i]:cut[j].setdefault(t,[]).append((i,s))
            if j==n:end+=[(i,s,None) for s in C.get(w,()) if s in cut[i]]
    end+=[(i,s,t) for t in cut[n] for i,s in cut[n][t]] if n else []
    if not end:return None
    i,s,t=rnd.choice(end);P=[(i,n,s,t)]
    while i:
        t=s;i,s=rnd.choice(cut[i][s]);P.append((i,P[-1][0],s,t))
    lo,hi=0,sum(B[a].count('(') for a in word);lab=[];w=None
    for i,j,s,t in reversed(P):
        W=tuple(word[i:j]);l,g=R[W][s,t] if t is not None else (C[W][s],None);m=len(l)
        if w is not None and w<lo:l=[m-1-x for x in l];g=None if g is None else m-g
        if g is None:assert m==hi-lo;g=m
        l=[lo+x if x<g else hi-m+x for x in l];lab+=l;w=l[tree(B,W)[1][-1]];lo+=g;hi-=m-g
    par,sp=tree(B,word);assert is_graceful(par,lab);return len(par)
if __name__=='__main__':
    S,R,C=load(sys.argv[1]);B=S['letters'];big=rings(B,R,C)
    print(len(B),'bushes;',sum(map(len,R.values())),'rings,',sum(map(len,C.values())),'last pieces, each graceful with slot and depth as stated; largest ring',big,'nodes; depths',sorted({t for d in R.values() for _,t in d}))
    if sys.argv[2:3]==['replay']:
        r,h,c,f=replay(S,B,R,C);print('every word can be finished: r =',r,'home sets',[[i for i in range(8) if x>>i&1] for x in h],'cases',c,'longest stretch without a landing',f,'spine nodes')
    if sys.argv[2:3]==['small']:
        N=int(sys.argv[3]);z=[b.count('(') for b in B];rnd=random.Random(1);cnt=0
        def go(w,k):
            global cnt
            if w:assert build(B,R,C,w,rnd);cnt+=1
            for a in range(len(B)):
                if k+z[a]<=N:go(w+[a],k+z[a])
        go([],0);print('all',cnt,'words with at most',N,'nodes built and tested: 0 wrong')
    if sys.argv[2:3]==['grow']:
        cnt,size,seed=map(int,sys.argv[3:6]);rnd=random.Random(seed);top=0
        for q in range(cnt):
            z=0;w=[];goal=rnd.randint(size//3,size);p=[rnd.random()**rnd.choice([0,1,3,8]) for _ in B]
            per=[rnd.randrange(len(B)) for _ in range(rnd.randint(1,7))]
            while True:
                a=rnd.choices(range(len(B)),p)[0] if q%2 else per[len(w)%len(per)]
                if z+B[a].count('(')>goal:break
                w.append(a);z+=B[a].count('(')
            x=build(B,R,C,w,rnd);assert x,('no line',w);top=max(top,x)
        print(cnt,'random or periodic whole trees, largest',top,'nodes: 0 wrong')
