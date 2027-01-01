"""Independent check of a labelling, from the edge list and the numbers only. Usage: check.py file
file: n; then n-1 lines 'u v'; then n numbers (node 0..n-1)."""
import sys
def check(n,edges,num):
    assert len(edges)==n-1 and len(num)==n
    p=list(range(n))
    def find(v):
        while p[v]!=v: p[v]=p[p[v]]; v=p[v]
        return v
    for u,v in edges:
        a,b=find(u),find(v); assert a!=b,'cycle'; p[a]=b
    assert sorted(num)==list(range(n)),'numbers are not 0..n-1'
    assert sorted(abs(num[u]-num[v]) for u,v in edges)==list(range(1,n)),'lengths are not 1..n-1'
    return True
if __name__=='__main__':
    t=iter(map(int,open(sys.argv[1]).read().split())); n=next(t)
    e=[(next(t),next(t)) for _ in range(n-1)]; check(n,e,[next(t) for _ in range(n)]); print('graceful: n =',n)
