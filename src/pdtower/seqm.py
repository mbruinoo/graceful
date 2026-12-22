#!/usr/bin/env python3
"""seqm.py J K SEED [all] < trees: removal sequences of J nodes, none of them v, marked a, b, c, ...; K random ones per tree, or all of them up to symmetry. While taking off, v stays; a node may go once its children are gone."""
import sys,random
J,K,R=int(sys.argv[1]),int(sys.argv[2]),random.Random(int(sys.argv[3]));ALL='all' in sys.argv
def rd(s):
    par=[];st=[]
    for c in s:
        if c=='(':par.append(st[-1] if st else -1);st.append(len(par)-1)
        elif c==')':st.pop()
    return par
def code(par,M):
    n=len(par);ch=[[] for _ in range(n)]
    for i in range(n-1,-1,-1):
        c='('+(chr(97+M.index(i)) if i in M else '')+''.join(sorted(ch[i]))+')'
        if i:ch[par[i]].append(c)
    return c
for l in sys.stdin:
    t=[w for w in l.split() if w[0]=='(']
    if not t: continue
    par=rd(t[0]);n=len(par);kids=[0]*n
    for p in par[1:]:kids[p]+=1
    S=set()
    def go(M,k):
        if len(M)==J: S.add(code(par,M));return
        L=[i for i in range(1,n) if k[i]==0 and i not in M]
        for x in (L if ALL else [R.choice(L)] if L else []):
            k2=k[:];k2[par[x]]-=1;go(M+[x],k2)
    if n<=J+2: continue
    if ALL: go([],kids)
    else:
        for _ in range(4*K):
            if len(S)<K: go([],kids)
    for q in sorted(S):print(q)
