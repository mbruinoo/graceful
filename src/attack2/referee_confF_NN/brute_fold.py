import itertools
from collections import Counter
tot=0
for n in range(1,7):
    N2=2*n; cnt=0; fr=set()
    for tau in itertools.permutations(range(1,n+1)):
        for marks in itertools.product('DA',repeat=n):
            rho=[0]*(N2+2)
            for x in range(1,n+1):
                rho[x]=tau[x-1] if marks[x-1]=='D' else N2+1-tau[x-1]
                rho[N2+1-x]=N2+1-rho[x]
            assert sorted(rho[1:N2+1])==list(range(1,N2+1))
            jm=Counter(rho[x]-x for x in range(1,N2+1))
            v=[(tau[x-1]-x) if marks[x-1]=='D' else N2+1-tau[x-1]-x for x in range(1,n+1)]
            assert jm==Counter(v+[-a for a in v])
            fr.add(tuple(rho[1:N2+1])); cnt+=1
    # independent enumeration of all centrally symmetric permutations
    sym=[]
    def rec(x,used,pre):
        if x>n:
            sym.append(tuple(pre)); return
        for y in range(1,N2+1):
            if y in used or N2+1-y in used: continue
            rec(x+1,used|{y,N2+1-y},pre+[y])
    rec(1,frozenset(),[])
    S=set()
    for pre in sym:
        S.add(tuple(list(pre)+[N2+1-pre[n-1-i] for i in range(n)]))
    # verify these are symmetric perms and equal to the set from the lemma
    for r in S:
        assert all(r[N2-1-i]==N2+1-r[i] for i in range(N2)) and sorted(r)==list(range(1,N2+1))
    print(n,'marked taus',cnt,'distinct rho',len(fr),'symmetric perms',len(S),'equal sets',S==fr, '2^n n!',2**n*__import__('math').factorial(n))
    tot+=cnt
print('total marked tau checked',tot)
