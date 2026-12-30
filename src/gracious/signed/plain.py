# plain second program: signed counts by permutations (n<=7); and, for each tree on n-1 nodes, the counts after adding a leaf at each node
import itertools,sys,subprocess
def sgn(a): return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
def count(p,n):
    c=[0]*n
    for i in range(1,n): c[i]=1-c[p[i]]
    S=C=0
    for q in itertools.permutations(range(1,n)):
        f=(0,)+q; l=[(f[i]-f[p[i]] if c[i] else f[p[i]]-f[i])%n for i in range(1,n)]
        if len(set(l))==n-1: C+=1; S+=sgn(q)*sgn(l)
    return S,C
if __name__=="__main__":
    n=int(sys.argv[1]); 
    for L in open(sys.argv[2]):
        p=[0]+[int(x) for x in L.split()]
        r=[count(p+[v],n) for v in range(n-1)]
        print(L.strip(),'| leaf at each node:',[a//(n-1) for a,_ in r],'sum',sum(a for a,_ in r)//(n-1),'of',[b//(n-1) for _,b in r])
