# second program (plain brute force): k-gracious counts for n<=7, and the mod 2 -> mod 4 failures for n<=10
import itertools
from collections import Counter
from trees import trees
def col(t):
    c=[0]
    for i in range(1,len(t)): c.append(1-c[t[i]])
    return c
def good(t,c,f,k,m,V,E):
    return Counter(f)==V and Counter(((f[i]-f[t[i]]) if c[i] else (f[t[i]]-f[i]))%k for i in range(1,m+1))==E
def need(m,k): return Counter(x%k for x in range(m+1)), Counter(x%k for x in range(1,m+1))
for n in (6,7):
    m=n-1; out=[]
    for t in trees(n):
        c=col(t); row=[]
        for k in range(2,2*n):
            V,E=need(m,k)
            row.append(sum(good(t,c,f,k,m,V,E) for f in set(itertools.permutations([x%k for x in range(n)]))))
        out.append(row)
    ref=[list(map(int,l.split())) for l in open(f'c{n}.txt')]
    print('counts n',n,'agree' if sorted(out)==sorted(ref) else 'DIFFER')
for n in range(5,11):
    m=n-1; tot=bad=0
    V2,E2=need(m,2); V4,E4=need(m,4)
    for t in trees(n):
        c=col(t)
        f4=[]
        def rec(i,f,v,e):
            if i==n: f4.append(tuple(x%2 for x in f)); return
            for x in range(4):
                if v[x]==0: continue
                d=None
                if i:
                    d=((x-f[t[i]]) if c[i] else (f[t[i]]-x))%4
                    if e[d]==0: continue
                    e[d]-=1
                v[x]-=1; rec(i+1,f+[x],v,e); v[x]+=1
                if i: e[d]+=1
        rec(0,[],dict((x,V4[x]) for x in range(4)),dict((x,E4[x]) for x in range(4)))
        up=set(f4)
        for f in set(itertools.permutations([x%2 for x in range(n)])):
            if good(t,c,f,2,m,V2,E2): tot+=1; bad+= f not in up
    print('lift n',n,bad,'/',tot,flush=True)
