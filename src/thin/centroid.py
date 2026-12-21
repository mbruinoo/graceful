# centroid.py [EDGE]: edge lists on stdin -> bracket strings rooted at each centroid (tab: tree index, root). EDGE: the tree plus " | x-y" for the most evenly cutting edges
import sys
from allroots import rows
def info(s):
    E=[tuple(map(int,e.split('-'))) for e in s.split()];n=len(E)+1;A=[[] for _ in range(n)]
    for a,b in E:A[a].append(b);A[b].append(a)
    o=[0];p=[-1]*n
    for x in o:
        for y in A[x]:
            if y!=p[x]:p[y]=x;o.append(y)
    z=[1]*n
    for x in reversed(o):
        if p[x]>=0:z[p[x]]+=z[x]
    c=[x for x in range(n) if max([n-z[x]]*(x!=0)+[z[y] for y in A[x] if y!=p[x]])*2<=n]
    b=max(min(z[x],n-z[x]) for x in range(1,n))
    return E,A,c,[(p[x],x) for x in range(1,n) if min(z[x],n-z[x])==b]
if __name__=='__main__':
    sys.setrecursionlimit(99999)
    for i,s in enumerate(sys.stdin):
        s=s.strip()
        if not s: continue
        E,A,c,b=info(s)
        if len(sys.argv)>1: print(s,'|',*('%d-%d'%e for e in b)); continue
        def enc(x,p): return '('+''.join(sorted((enc(y,x) for y in A[x] if y!=p),reverse=True))+')'
        for x in c: print(enc(x,-1),i,x,sep='\t')
