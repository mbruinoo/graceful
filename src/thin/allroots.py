# allroots.py [LEAF]: edge lists ("0-1 1-2 ...") on stdin -> one bracket string per class of root dot, "string <tab> tree index <tab> root <tab> degree of root <tab> ecc <tab> diam <tab> length of the bare leg the root is the tip of (0: root is not a leaf)"
import sys
def rows(A):
    n=len(A)
    def enc(x,p): return '('+''.join(sorted((enc(y,x) for y in A[x] if y!=p),reverse=True))+')'
    def ecc(x):
        s=[(x,-1,0)];m=0
        while s:
            a,p,d=s.pop();m=max(m,d);s+=[(b,a,d+1) for b in A[a] if b!=p]
        return m
    e=[ecc(x) for x in range(n)];D=max(e);seen=set()
    for x in range(n):
        k=enc(x,-1)
        if k in seen: continue
        seen.add(k);l=0
        if len(A[x])==1:
            p,c=-1,x
            while True:
                q=[y for y in A[c] if y!=p]
                if len(q)!=1 or (c!=x and len(A[c])!=2): break
                p,c=c,q[0];l+=1
        yield k,x,len(A[x]),e[x],D,l
if __name__=='__main__':
    sys.setrecursionlimit(9999)
    for i,s in enumerate(sys.stdin):
        E=[tuple(map(int,e.split('-'))) for e in s.split()]
        if not E: continue
        A=[[] for _ in range(len(E)+1)]
        for a,b in E: A[a].append(b);A[b].append(a)
        for r in rows(A):
            if len(sys.argv)>1 and r[2]!=1: continue
            print(*((r[0],i)+r[1:]),sep='\t')
