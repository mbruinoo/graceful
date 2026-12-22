"""Corollary V on every rooted tree (= pair (tree, v) up to symmetry) with n <= N nodes: hypothesis, truth, explicit line."""
from lib import *
N=int(sys.argv[1]);B=12;R=rooted(N);A=slots();W=wits();Z={int(l.split()[1]) for l in open(S+'zero.txt')}
def order(ch,full):                           # an order meeting the hypothesis, or None
    if full and not all(A.get(c.h,0)==(1<<c.far)-1 for c in ch): return None
    seen=set()
    def go(left,t,o):
        if (left,t) in seen: return None
        seen.add((left,t));last=len(left)==1;pr=None
        for x,i in enumerate(left):
            C=ch[i]
            if C.h==pr: continue
            pr=C.h;ok=A.get(C.h,0)>>t&1 if t<C.far else 0
            ok2=last and C.near<=t<C.n and A.get(C.h,0)>>(C.n-1-t)&1
            if last and (ok or ok2): return o+[(i,'a' if ok else 'b')]
            if not last and ok:
                g=go(left[:x]+left[x+1:],t+C.near,o+[(i,'a')])
                if g: return g
        return None
    return go(tuple(range(len(ch))),0,[]) if ch else []
def make(t,o):
    L=(1,1,0,[]);d=0
    for i,k in o:
        C=t.ch[i]
        if k=='a': L=put(L,W[C.h,d]);d+=C.near
        else:
            u=W[C.h,C.n-1-d];u=u if u[2]<u[1] else flip(u);M,g,v,E=L
            L=(M+C.n,g,0,[(i,j+C.n) for i,j in E]+[(i+g,j+g) for i,j in u[3]]+[(0,g+u[2])])
    return L
print('n | pairs (tree,v) | v on 0 exists | hypothesis of V | of these v of degree>=3: pairs, hyp | hyp with "full" weakened to "needed slot is in the set": all, deg>=3 | hyp but no v on 0 | lines built, wrong | last turned')
for n in range(1,N+1):
    a=z=h=p3=h3=w=w3=ct=bl=bd=tu=0
    for t in R[n]:
        a+=1;z+=t.h in Z;d3=len(t.ch)>=3;p3+=d3;o=order(t.ch,1);q=o if o is not None else order(t.ch,0)
        w+=q is not None;w3+=d3 and q is not None
        if q is not None and t.h not in Z: ct+=1
        if o is not None: h+=1;h3+=d3;tu+=bool(o) and o[-1][1]=='b'
        if q is not None and n<=B:
            bl+=1;L=make(t,q);L=(L[0],L[1],L[2],L[3]);e=bad(L,t.h,0,throat=False);bd+=bool(e)
    print(n,'|',a,'|',z,'|',h,'|',p3,h3,'|',w,w3,'|',ct,'|',bl,bd,'|',tu,flush=True)
