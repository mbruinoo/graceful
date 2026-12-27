"""names.py < words: trees by code (as whole.cpp prints them): nodes, code, all words given for it.  A word is read after the first spine node (the cap), last letter e = the other end."""
import sys
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
def adj(w):
    a={}; 
    def e(x,y): a.setdefault(x,[]).append(y); a.setdefault(y,[]).append(x)
    e("s",0); w=w[:-1]
    for i,c in enumerate(w):
        e(i,i+1)
        for j,k in enumerate(H[c]):
            e(i,(i,j))
            for t in range(k): e((i,j),(i,j,t))
    return a
def canon(a):
    n=len(a); deg={v:len(a[v]) for v in a}; L=[v for v in a if deg[v]<=1]; r=n; dead=set()
    while r>2:
        r-=len(L); N=[]
        for v in L:
            dead.add(v)
            for u in a[v]:
                if u not in dead:
                    deg[u]-=1
                    if deg[u]==1: N.append(u)
        L=N
    f=lambda v,p: "("+"".join(sorted(f(u,v) for u in a[v] if u!=p))+")"
    return min(f(c,None) for c in L)
if __name__=="__main__":
    D={}
    for w in sys.stdin.read().split(): D.setdefault(canon(adj(w)),[]).append(w)
    for k,v in D.items(): print(len(adj(v[0])),k,*v)
