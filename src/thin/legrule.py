# legrule.py N..: rule "tip of a longest bare leg on the end, rest graceful, every other leaf comes off" on all trees on N dots (tables.sh N-1 first): trees where no / not every such tip works
import sys
from split_lib import enc
sys.setrecursionlimit(9999)
for N in map(int,sys.argv[1:]):
    G={l.split()[0] for l in open(f'out/hh{N-1}') if int(l.split()[6])>0};n=a=b=0;xa=[]
    for s in open(f'out/trees{N}.txt'):
        E=[tuple(map(int,e.split('-'))) for e in s.split()];A=[[] for _ in range(N)]
        for x,y in E:A[x].append(y);A[y].append(x)
        r=[]
        for x in range(N):
            if len(A[x])==1:
                p,q=x,A[x][0];l=1
                while len(A[q])==2:p,q=q,[z for z in A[q] if z!=p][0];l+=1
                r.append((l,enc([[z for z in t if z!=x] for t in A],A[x][0]) in G))
        m=max(l for l,_ in r);r=[k for l,k in r if l==m];n+=1;b+=not all(r)
        if not any(r):a+=1;xa.append(s.strip())
    print(N,'trees',n,'no such tip works',a,'not every such tip works',b,xa[:2])
