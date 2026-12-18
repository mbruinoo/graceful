# Smallest deep vertex of degree >= 3: centre of the spider S(2,2,2), n = 7.  All labellings with 0 on the centre,
# and which leaves can be "added last" (Lemma IC: the leaf's bracket has length k, exactly the longer brackets straddle its label).
import itertools
E=[(0,1),(0,2),(0,3),(1,4),(2,5),(3,6)]   # centre 0; legs 0-1-4, 0-2-5, 0-3-6
seen=set()
for perm in itertools.permutations(range(1,7)):
    f=(0,)+perm
    L=sorted(abs(f[a]-f[b]) for a,b in E)
    if L!=[1,2,3,4,5,6]: continue
    legs=tuple(sorted((f[i],f[i+3]) for i in (1,2,3)))
    if legs in seen: continue
    seen.add(legs)
    out=[]
    for i in (4,5,6):
        p=f[i]; k=abs(f[i]-f[i-3])
        ok=all((min(f[a],f[b])<p<max(f[a],f[b]))==(abs(f[a]-f[b])>k) for a,b in E if (a,b)!=(i-3,i))
        if ok:
            g=[x-(x>p) for x in f]; 
            out.append('leaf %d (length %d) -> legs %s'%(p,k,[(g[j],g[j+3]) if j+3!=i else (g[j],) for j in (1,2,3)]))
    print('legs (inner,outer):',legs,'|',out or 'no leaf removable')
