# small_facts.py : the worked examples of the write-up, and the counts of trees with all legs of 2 or more (own tree generator, free trees by canonical centre codes).
import sys; from collections import Counter,defaultdict
sys.argv=['x','.', '3']
def g(E): return sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1)) and sorted({x for e in E for x in e})==list(range(len(E)+1))
steps=[("v0 a2 h1 b4 c3","v-a v-b v-c a-h","h"),("v0 a3 h1 l2 b5 c4","v-a v-b v-c a-h h-l","l"),("v0 a5 h3 l2 b4 b'1 c6","v-a v-b v-c a-h h-l b-b'","b'"),
("v0 a6 h1 l5 b7 b'4 c2 c'3","v-a v-b v-c a-h h-l b-b' c-c'","c'"),("v0 a8 h6 l3 l'2 b7 b'1 c5 c'4","v-a v-b v-c a-h h-l b-b' c-c' h-l'","l'")]
import re
for s,e,y in steps:
    P={re.match(r"([a-z]'?)(\d+)",x).group(1):int(re.match(r"([a-z]'?)(\d+)",x).group(2)) for x in s.split()}
    E=[tuple(x.split('-')) for x in e.split()]; L=[(P[a],P[b]) for a,b in E]
    M=[(P[a]-(P[a]>P[y]),P[b]-(P[b]>P[y])) for a,b in E if y not in(a,b)]
    print(y,'graceful',g(L),'comes off alone',g(M),'v on 0',P['v']==0)
print('two arms',g([(0,8),(0,7),(0,6),(1,6),(1,5),(0,3),(2,4),(2,3)]),'three legs of 2',g([(0,6),(1,6),(1,5),(2,5),(1,3),(3,4)]))
def rooted(N):
    F={1:['()']}
    def fs(m,mx,cap):
        if m==0: yield (); return
        for s in range(min(m,mx),0,-1):
            for i,t in enumerate(F[s]):
                if s==mx and i>cap: break
                for r in fs(m-s,s,i): yield (t,)+r
    for n in range(2,N+1): F[n]=['('+''.join(sorted(f))+')' for f in fs(n-1,n-1,10**9)]
    return F
def adj(s):
    st=[];A=[]
    for c in s:
        if c=='(':
            A.append([]); i=len(A)-1
            if st: A[st[-1]].append(i); A[i].append(st[-1])
            st.append(i)
        else: st.pop()
    return A
def code(A,u,q): return '('+''.join(sorted(code(A,w,u) for w in A[u] if w!=q))+')'
def canon(A):
    d=[len(a) for a in A]; L=[u for u in range(len(A)) if d[u]<=1]; left=len(A)
    while left>2:
        left-=len(L); M=[]
        for u in L:
            for w in A[u]:
                d[w]-=1
                if d[w]==1: M.append(w)
        L=M
    return min(code(A,u,-1) for u in L)
F=rooted(14)
for n in range(7,15):
    S=set(); a=b=0
    for t in F[n]:
        A=adj(t); k=canon(A)
        if k in S: continue
        S.add(k); br=[u for u in range(n) if len(A[u])>2]; leaf=[u for u in range(n) if len(A[u])==1]
        if br and all(len(A[A[u][0]])==2 for u in leaf): a+=1; b+=len(br)==1
        if len(br)>=2 and any(len(A[A[u][0]])>2 for u in leaf): pass
    print(n,'trees',len(S),'all legs of 2 or more, no path:',a,'of them spiders:',b)
