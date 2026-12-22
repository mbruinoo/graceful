# Two hand statements of stair_B.md section 4, tested from the definitions.
# (1) seats: staircase box (lam; L, R).  Any two seats x, y of lam: the recipe gives two trees that differ in lam only.
# (2) d = 2: freeze all brackets longer than 2.  Completions are split exactly when the unit brackets and the 2-brackets each join the same two of the three pairs of parts.
import sys, itertools
def comps(n,ed):
    c=list(range(n))
    for a,b in ed:
        if c[a]!=c[b]: A,B=c[a],c[b]; c=[A if z==B else z for z in c]
    return c
def tree(n,ed): return len(ed)==n-1 and len(set(comps(n,ed)))==1
def seats(lam,L,R):
    N=lam+L+R-1; a,b=0,N; F=[(0,N)]            # a staircase with L slots left, R right
    while a+1<L or N-b+1<R:
        if a+1<L: a+=1
        else: b-=1
        F.append((a,b))
    assert b-a-1==lam and sorted(y-x for x,y in F)==list(range(lam+1,N+1))
    S=[(x,x+lam) for x in range(N-lam+1)]; S=[s for s in S if (a<s[0]<b)!=(a<s[1]<b)]; foot=lambda s: s[0] if a<s[0]<b else s[1]; k=0
    for e,f in itertools.combinations(S,2):
        x,y=sorted((foot(e),foot(f))); low=[]
        for s in range(lam-1,0,-1):
            if s==y-x: low.append((x,y)); continue
            c=comps(N+1,F+[e,f]+low); o=[(i,i+s) for i in range(N-s+1) if c[i]!=c[i+s]]; assert o; low.append(o[len(o)//2])
        assert tree(N+1,F+[e]+low) and tree(N+1,F+[f]+low) and sorted(q-p for p,q in F+[e]+low)==list(range(1,N+1)); k+=1
    return k
t=0
for lam in range(2,15):
    for L in range(1,7):
        for R in range(1,7): t+=seats(lam,L,R)
print('seats: pairs of lam-seats',t,'all one jump apart in some pair of completions')
def two(N):
    nF=sp=bad=0
    def gen(d,F,c):
        nonlocal nF,sp,bad
        if d==2:
            nF+=1; ids=sorted(set(c)); assert len(ids)==3
            U=[(i,i+1) for i in range(N) if c[i]!=c[i+1]]; D=[(i,i+2) for i in range(N-1) if c[i]!=c[i+2]]
            pr=lambda s: frozenset((c[s[0]],c[s[1]]))
            st=[(u,w) for u in U for w in D if pr(u)!=pr(w)]; assert st
            seen={st[0]}; q=[st[0]]
            for u,w in q:
                for z in st:
                    if z not in seen and (z[0]==u or z[1]==w): seen.add(z); q.append(z)
            split=len(seen)<len(st); S1=set(map(pr,U)); S2=set(map(pr,D)); sp+=split; bad+=split!=(S1==S2 and len(S1)==2); return
        for i in range(N-d+1):
            if c[i]!=c[i+d]: A,B=c[i],c[i+d]; gen(d-1,F+[(i,i+d)],[A if z==B else z for z in c])
    gen(N,[],list(range(N+1))); return nF,sp,bad
for N in range(3,10): print('d=2, N=%d: forests %d, split %d, criterion wrong %d'%((N,)+two(N)))
