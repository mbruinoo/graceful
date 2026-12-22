# check.py N : slot sets, marked sets (A, B) and the balance rule again from the definitions, by all permutations; no code shared with sets.cpp / marks.cpp
import sys
from itertools import permutations
def parse(m):
    p=[];st=[-1];mk=None
    for c in m:
        if c=='(': p.append(st[-1]);st.append(len(p)-1)
        elif c=='*': mk=len(p)-1
        else: st.pop()
    return p,mk
def grace(pos,E): return sorted(abs(pos[a]-pos[b]) for a,b in E)==list(range(1,len(E)+1))
def lines(p):
    n=len(p);E=[(p[u],u) for u in range(1,n)];col=[0]*n
    for u in range(1,n): col[u]=1-col[p[u]]
    A=[u for u in range(n) if not col[u]];B=[u for u in range(n) if col[u]]
    for x in permutations(A):
        for y in permutations(B):
            pos={u:i for i,u in enumerate(x+y)}
            if grace(pos,E): yield pos
def rest(pos,y): return {u:q-(q>pos[y]) for u,q in pos.items() if u!=y}
def S(p): return {q[0] for q in lines(p)}
def A(p,y):
    r=set();E=[(p[u],u) for u in range(1,len(p)) if u!=y]
    for q in lines(p):
        if grace(rest(q,y),E): r.add(q[0])
    return r
def B(p,k):                       # T = T' + y on p; back in T' the root's slot
    r=set();n=len(p);T=p+[k];E=[(p[u],u) for u in range(1,n)]
    for q in lines(T):
        z=rest(q,n)
        if grace(z,E): r.add(z[0])
    return r
if __name__=='__main__':
    N=int(sys.argv[1]);bits=lambda s:sum(1<<t for t in s);c=[0,0]
    for l in open('out/s13.txt'):
        m,f,s,b,j=l.split()
        if len(m)//2<=N and len(m)>2:
            c[0]+=1;assert bits(S(parse(m)[0]))==int(s),l
    for l in open('out/m12.txt'):
        k,m,f,a,s=l.split();p,y=parse(m)
        if len(p)<=N-(k=='B'): c[1]+=1;assert bits((A if k=='A' else B)(p,y))==int(a),l
    print('plain sets',c[0],'marked sets',c[1],'all agree')
