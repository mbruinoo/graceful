# ulleaf.py N: UL with a leaf on the end, rest graceful, for all trees on N dots, from the table out/hh(N-1) of tables.sh. Rules: some leaf; some / every leaf on a dot of largest degree; end of a longest path
import sys
from collections import Counter
from split_lib import enc
sys.setrecursionlimit(9999)
N=int(sys.argv[1]);G={l.split()[0] for l in open(f'out/hh{N-1}') if int(l.split()[6])>0};c=Counter();ex={}
def ecc(A,x):
    d={x:0};q=[x]
    for a in q:
        for b in A[a]:
            if b not in d:d[b]=d[a]+1;q.append(b)
    return max(d.values())
for s in open(f'out/trees{N}.txt'):
    E=[tuple(map(int,e.split('-'))) for e in s.split()];A=[[] for _ in range(N)]
    for a,b in E:A[a].append(b);A[b].append(a)
    L=[x for x in range(N) if len(A[x])==1];ok={x:enc([[z for z in a if z!=x] for a in A],A[x][0]) in G for x in L};D=max(map(len,A));m=max(len(A[A[x][0]]) for x in L);e=[ecc(A,x) for x in L];dm=max(e)
    sets={'some leaf':any(ok.values()),'every leaf':all(ok.values()),'some leaf on the leaf-bearing dot of largest degree':any(ok[x] for x in L if len(A[A[x][0]])==m),'every such leaf':all(ok[x] for x in L if len(A[A[x][0]])==m),
      'some end of a longest path':any(ok[x] for x,y in zip(L,e) if y==dm),'every end of a longest path':all(ok[x] for x,y in zip(L,e) if y==dm)}
    for k,v in sets.items():
        if not v:c[k]+=1;ex.setdefault(k,s.strip())
    c['trees']+=1
print(N,'trees',c['trees'],'| fails:',*('%s: %d (%s);'%(k,c[k],ex.get(k,'')) if N<11 or k in('some leaf','some leaf on the leaf-bearing dot of largest degree','every such leaf') else '%s: %d;'%(k,c[k]) for k in sets))
