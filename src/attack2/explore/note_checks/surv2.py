import sys, itertools
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/moves')
from core import tree, leaves, defect, remove
def rem(E): n=len(E)+1; return [v for v in leaves(E,n) if defect(E,v)==0] if len(E)>1 else []
def ends(E,names,memo):
    key=(E,tuple(names))
    if key in memo: return memo[key]
    R=rem(E); out=set()
    if not R: out={(E,tuple(names))}
    for v in R:
        out|=ends(remove(E,v),[x for i,x in enumerate(names) if i!=v],memo)
    memo[key]=out; return out
for n in range(3,9):
    m=n-1; bad=0; badsmall=0; tot=0
    for pos in itertools.product(*[range(n-d) for d in range(1,m+1)]):
        E=tuple(sorted((pos[d-1],pos[d-1]+d) for d in range(1,m+1)))
        if not tree(E,n): continue
        tot+=1; S=ends(E,list(range(n)),{})
        if len({e for e,_ in S})>1: bad+=1
        if len(next(iter(S))[0])>=2 and len(S)>1: badsmall+=1
    print(n,tot,'placement-disagree',bad,'survivor-disagree (core>=2 brackets)',badsmall)
