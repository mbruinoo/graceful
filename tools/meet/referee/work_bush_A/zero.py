"""Referee A: exact search, own code. Bare path of k nodes, then x with a 2-leg and a neighbour y with two leaves; v = first node on slot 0.
Lengths are laid longest first. Also the tree of the smallest open bush ((())(())(())) as spiders a,b,2,2,2."""
import sys
def exists(n,E,v0):
    nb=[[] for _ in range(n)]
    for a,b in E:nb[a].append(b);nb[b].append(a)
    lab=[-1]*n;at=[-1]*n;used=[False]*n
    sys.setrecursionlimit(10000)
    def put(u,x,l,us):
        lab[u]=x;at[x]=u
        for w in nb[u]:
            if lab[w]>=0:
                d=abs(lab[w]-x)
                if used[d] or d>l:return False
                used[d]=True;us.append(d)
        return True
    def rec(l):
        while l and used[l]:l-=1
        if l==0:return all(x>=0 for x in lab)
        for i in range(n-l):
            j=i+l;a,b=at[i],at[j]
            if a>=0 and b>=0:continue
            if a<0 and b<0:mv=[((u,i),(w,j)) for u in range(n) if lab[u]<0 for w in nb[u] if lab[w]<0]
            else:
                k,e=(a,j) if a>=0 else (b,i);mv=[((u,e),) for u in nb[k] if lab[u]<0]
            for m in mv:
                us=[];ok=True;done=[]
                for u,x in m:
                    done.append((u,x));ok=put(u,x,l,us)
                    if not ok:break
                if ok and rec(l):return True
                for d in us:used[d]=False
                for u,x in done:lab[u]=-1;at[x]=-1
        return False
    if v0 is not None:lab[v0]=0;at[0]=v0
    return rec(n-1)
for k in range(0,9):
    E=[(i,i+1) for i in range(k)]                    # nodes 0..k, x = k
    n=k+1;x=k
    E+=[(x,n),(n,n+1),(x,n+2),(n+2,n+3),(n+2,n+4)];n+=5
    print('k =',k,'nodes',n,'line with v on 0:',exists(n,E,0),flush=True)
