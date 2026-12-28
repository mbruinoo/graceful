# python3 -I forced.py   (all trees to 12 nodes, every alpha labelling; output: n, trees, checks, failures; about 4 min)
# independent: all trees to N nodes, all alpha labellings by brute force, test section 6 statement at every qualifying node
import itertools,collections
def canon(a):
    def f(v,p): return "("+"".join(sorted(f(u,v) for u in a[v] if u!=p))+")"
    return min(f(v,-1) for v in range(len(a)))
T=[[[[]]]]
level=[[[1],[0]]]; tot=bad=0
for n in range(2,13):
    if n>2:
        S={}
        for a in level:
            for v in range(len(a)):
                b=[list(x) for x in a]+[[v]]; b[v].append(len(a)); S[canon(b)]=b
        level=list(S.values())
    for a in level:
        col=[None]*n; col[0]=0; st=[0]
        while st:
            v=st.pop()
            for u in a[v]:
                if col[u] is None: col[u]=1-col[v]; st.append(u)
        conds=[]
        for v in range(n):
            for p in (2,3,4,5,7):
                r=[{(len(a[u])+(u==v))%p for u in range(n) if col[u]==c} for c in (0,1)]
                if len(r[0])==1 and len(r[1])==1: conds.append((v,p,min(r[col[v]]),min(r[1-col[v]])))
        if not conds: continue
        A=[u for u in range(n) if col[u]==0]; B=[u for u in range(n) if col[u]==1]; k=len(A)
        order=[0]; 
        for v in order:
            order+=[u for u in a[v] if u not in order]
        lab=[None]*n; used=[set(),set()]; L=set()
        def go(i):
            if i==n:
                global tot,bad
                for v,p,x0,y0 in conds:
                    x=lab[v]; kk=len(A) if col[v]==0 else len(B); l=n-kk; m=n-1
                    want=(x0*kk*(kk-1)//2+y0*l*(l-1)//2-m*(m-1)//2)%p
                    tot+=1
                    ok = x%p==want and (p==2 or (x%p==0 and (kk-1-x)%p==0))
                    bad+=not ok
                return
            v=order[i]; c=col[v]
            for x in range(k if c==0 else n-k):
                if x in used[c]: continue
                s=[x+lab[u] for u in a[v] if lab[u] is not None]
                if any(y in L for y in s) or len(set(s))<len(s): continue
                lab[v]=x; used[c].add(x); L.update(s); go(i+1); lab[v]=None; used[c].discard(x); L.difference_update(s)
        go(0)
    print(n,len(level),tot,bad,flush=True)
