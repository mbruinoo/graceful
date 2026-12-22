#!/usr/bin/env python3
"""fam.py kind args : leafy test trees (every non-leaf node has a leaf), one per line
 comb k j       path of k nodes, j leaves on every node
 spider l1,l2.. j   spider core with those legs, j leaves on every node
 rand k c seed j    random core on k nodes, 1..j leaves on each
 thin k c seed j    random core of few branches (path with a few extra legs)
 lob k c seed       core = caterpillar with random hairs, one leaf on each core node"""
import sys,random
def out(E,k,J,r):
    E=list(E);n=k
    for v in range(k):
        for _ in range(J if isinstance(J,int) else r.randint(1,J[1])): E.append((v,n));n+=1
    print(' '.join('%d-%d'%e for e in E))
if __name__=='__main__':
    k=sys.argv[1];A=sys.argv[2:]
    if k=='comb': n=int(A[0]);out([(i,i+1) for i in range(n-1)],n,int(A[1]),None)
    elif k=='spider':
        E=[];n=1
        for l in map(int,A[0].split(',')):
            p=0
            for _ in range(l):E.append((p,n));p=n;n+=1
        out(E,n,int(A[1]),None)
    else:
        n,c,s=map(int,A[:3]);j=int(A[3]) if len(A)>3 else 1;r=random.Random(s)
        for _ in range(c):
            if k=='rand':E=[(r.randrange(v),v) for v in range(1,n)]
            elif k=='thin':E=[(r.randrange(v) if r.random()<4/n else v-1,v) for v in range(1,n)]
            elif k=='lob':
                m=max(2,n//2);E=[(i,i+1) for i in range(m-1)]+[(r.randrange(m),v) for v in range(m,n)]
            out(E,n,1 if j==1 else ('r',j),r)
