"""check.py [cases]: Lemma K of notes/coarse_tree.md, built and tested literally on random cases (no code shared with coarse.cpp).
Pieces: alpha-labelled trees with side sizes (x,y), s=x+y. Joint: two nodes of the same side letter and the same depth."""
import random,sys
def alphas(k,x,R):
    """one random tree with a labelling: low side A = 0..x-1, high side B = x..k-1, every length 1..k-1 once"""
    while True:
        E=[];ok=True
        for l in range(1,k):
            c=[(i,i+l) for i in range(x) if x<=i+l<k]
            E.append(R.choice(c))
        p=list(range(k))
        def f(a):
            while p[a]!=a:a=p[a]
            return a
        for a,b in E:
            a,b=f(a),f(b)
            if a==b:ok=False;break
            p[a]=b
        if ok:return E
def graceful(k,R):
    while True:                      # random graceful tree on 0..k-1
        E=[(lambda i:(i,i+l))(R.randrange(k-l)) for l in range(1,k)];p=list(range(k))
        def f(a):
            while p[a]!=a:a=p[a]
            return a
        ok=True
        for a,b in E:
            a,b=f(a),f(b)
            if a==b:ok=False;break
            p[a]=b
        if ok:return E
def pos(i,g,m,x,s,a=None):
    """number of node i of the piece with coarse label g. a=None: pieces only, g=0..m-1. Else root piece of a low nodes, coarse labels g=1..m"""
    if a is None: return g*s+i if i<x else (m-1-g)*s+i
    h=g-1;y=s-x
    return a+h*s+y+i if i<x else a+(m-1-h)*s+i-x
def build(C,P,joints,m,x,s,root=None):
    """C coarse edges (graceful numbers); P[g] edges of piece g; joints[e]=(side,depth); root=(edges,a,r)"""
    E=[];a=None
    if root:
        RE,a,r=root;rp=lambda i:i if i<a else i+m*s
        E+=[(rp(u),rp(v)) for u,v in RE]
    for g in P:E+=[(pos(u,g,m,x,s,a),pos(v,g,m,x,s,a)) for u,v in P[g]]
    for (g,h),(sd,d) in zip(C,joints):
        q=[]
        for t in (g,h):
            if root and t==0:q.append(rp(a-1-d if sd==0 else a+d))
            else:q.append(pos(x-1-d if sd==0 else x+d,t,m,x,s,a))
        E.append(tuple(q))
    return E
def good(E,n):
    p=list(range(n))
    def f(a):
        while p[a]!=a:a=p[a]
        return a
    for a,b in E:
        if not(0<=a<n and 0<=b<n) or f(a)==f(b):return False
        p[f(a)]=f(b)
    return sorted(abs(a-b) for a,b in E)==list(range(1,n))
if __name__=="__main__":
    T=int(sys.argv[1]) if len(sys.argv)>1 else 2000;R=random.Random(7);okp=okr=bad=ctrl=0
    for _ in range(T):
        s=R.randint(2,7);x=R.randint(1,s-1);m=R.randint(2,6)
        for withroot in (0,1):
            k=m+withroot;C=graceful(k,R);P={g:alphas(s,x,R) for g in range(withroot,k)};root=None;n=m*s;lim=(x,s-x);ra=rb=99
            if withroot:
                r=R.randint(2,8);a=R.randint(1,r-1);root=(alphas(r,a,R),a,r);n+=r;ra,rb=a,r-a
            J=[]
            for g,h in C:
                z=withroot and 0 in(g,h);sd=R.randrange(2);J.append((sd,R.randrange(min(lim[sd],(ra,rb)[sd]) if z else lim[sd])))
            if good(build(C,P,J,m,x,s,root),n):
                if withroot:okr+=1
                else:okp+=1
            else:bad+=1
        # control: the same pieces, one joint with unequal depths must fail
        if x>1:
            k=m;C=graceful(k,R);P={g:alphas(s,x,R) for g in range(k)};E=build(C,P,[(0,0)]*(k-1),m,x,s);g,h=C[0]
            E[-(k-1)]=(pos(x-1,g,m,x,s),pos(x-2,h,m,x,s));ctrl+=not good(E,m*s);bad+=good(E,m*s)
    print("pieces only right",okp,"| with a root piece right",okr,"| wrong",bad,"| unequal-depth controls refused",ctrl)
    # Remark K': equal size s, sides may differ, if coarse labels g and m-1-g have equal sides; joint nodes carry the same label in their pieces
    ok=no=0
    for _ in range(T):
        s=R.randint(3,7);m=R.randint(2,6);X=[0]*m
        for g in range(m):X[g]=X[m-1-g]=R.randint(1,s-1)
        C=graceful(m,R);E=[]
        for g in range(m):E+=[tuple(g*s+i if i<X[g] else (m-1-g)*s+i for i in e) for e in alphas(s,X[g],R)]
        for g,h in C:
            i=R.choice([i for i in range(s) if i<min(X[g],X[h]) or i>=max(X[g],X[h])]);E.append(tuple(t*s+i if i<X[t] else (m-1-t)*s+i for t in(g,h)))
        if good(E,m*s):ok+=1
        else:no+=1
    print("sides differing between pairs: right",ok,"wrong",no)
