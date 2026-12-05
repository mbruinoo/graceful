# Coordinator: one more stem for any stem length (README Lemma 22.4), applied to every stored core.
import json,sys
from coord_core import build
def lift(J,A,M,m0,edges):
    m=m0+A+M
    x=[0]+[ (m-M-(i+1)//2+1) if i%2 else i//2 for i in range(1,A+1)]
    c=x[A]; f=(lambda y:c+y) if A%2==0 else (lambda y:c-y)
    E=[(f(a),f(b)) for a,b in edges]+[(x[i-1],x[i]) for i in range(1,A+1)]+[(0,m-t) for t in range(M)]
    return m,E
def growth(m,E,K,A,M):
    adj={}
    for a,b in E: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    if sorted(adj)!=list(range(m+1)) or len(E)!=m: return False
    if sorted(abs(a-b) for a,b in E)!=list(range(1,m+1)): return False
    st=[(0,None,m+1)]; n=0
    while st:
        v,p,pl=st.pop(); n+=1
        for w in adj[v]:
            if w==p: continue
            if abs(v-w)>=pl: return False
            st.append((w,v,abs(v-w)))
    if n!=m+1: return False
    deg=sorted(len(a) for a in adj.values())
    want=sorted([K]+[2]*(K*(A-1))+[M+1]*K+[1]*(K*M))
    return deg==want
tot=0;bad=[]
for fn in sys.argv[1:]:
    last={}
    for l in open(fn):
        C=json.loads(l); last[C["J"]]=C
    for J,C in last.items():
        for M in range(C["q"],C["q"]+40):
            m0,edges,_=build(C,M); m,E=lift(J,C["A"],M,m0,edges); tot+=1
            if not growth(m,E,J+1,C["A"],M): bad.append((fn,J,M))
print("lifted",tot,"bad",bad[:5])
