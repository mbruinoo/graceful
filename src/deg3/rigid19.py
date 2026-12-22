"""The 19-node exception, with only the numbers of edges kept.  Rows 0..12 (the root's side): one row of degree 2
(the root, at row t), two rows of degree 3 (the nodes d, d'), ten of degree 1.  Columns 0..5: degree 3 each.
Choose one cell (i, s-i) on every antidiagonal s = 0..17 so that every row and column gets its degree.
Prints, for each t, the pairs {p_d, p_d'} for which such a choice exists (ignoring whether the cells form a tree)."""
import itertools,sys
from functools import lru_cache
F,G=13,6
def solve(deg):
    rowleft=list(deg); colleft=[3]*G
    order=[]
    for k in range(18): order.append(k//2 if k%2==0 else 17-k//2)
    sols=[0]
    def rec(k):
        if k==18: sols[0]+=1; return True
        s=order[k]
        for i in range(max(0,s-G+1),min(F-1,s)+1):
            j=s-i
            if rowleft[i]>0 and colleft[j]>0:
                rowleft[i]-=1;colleft[j]-=1
                r=rec(k+1)
                rowleft[i]+=1;colleft[j]+=1
                if r and not ALL: return True
        return False
    rec(0); return sols[0]
ALL=False
for t in range(F):
    ok=[]
    for a,b in itertools.combinations([x for x in range(F) if x!=t],2):
        if t+2*(a+b)!=30: continue
        deg=[1]*F; deg[t]=2; deg[a]=3; deg[b]=3
        if solve(deg): ok.append((a,b))
    print('t',t,'degree patterns that fit:',ok)

def allsols(deg):
    rowleft=list(deg); colleft=[3]*G; cells=[]; out=[]
    order=[k//2 if k%2==0 else 17-k//2 for k in range(18)]
    def rec(k):
        if k==18: out.append(list(cells)); return
        s=order[k]
        for i in range(max(0,s-G+1),min(F-1,s)+1):
            j=s-i
            if rowleft[i]>0 and colleft[j]>0:
                rowleft[i]-=1;colleft[j]-=1;cells.append((i,j))
                rec(k+1)
                cells.pop();rowleft[i]+=1;colleft[j]+=1
    rec(0); return out
if len(sys.argv)>1:
    t=int(sys.argv[1])
    for a,b in [(x,y) for x,y in itertools.combinations(range(F),2) if t not in (x,y) and t+2*(x+y)==30]:
        deg=[1]*F; deg[t]=2; deg[a]=3; deg[b]=3
        for sol in allsols(deg):
            cols={j:sorted(i for i,jj in sol if jj==j) for j in range(G)}
            print((a,b),' '.join('c%d:%s'%(j,cols[j]) for j in range(G)))
