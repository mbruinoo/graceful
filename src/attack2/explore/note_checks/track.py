import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/moves')
from core import leaves, defect, remove, core
def rem(E): n=len(E)+1; return [v for v in leaves(E,n) if defect(E,v)==0] if len(E)>1 else []
def allseq(E, names):
    R=rem(E)
    if not R: return [([],E,names)]
    out=[]
    for v in R:
        nn=[x for i,x in enumerate(names) if i!=v]
        for s,c,cn in allseq(remove(E,v),nn): out.append(([names[v]]+s,c,cn))
    return out
E=tuple(sorted(eval(sys.argv[1]))); names=list(range(len(E)+1))
S=allseq(E,names)
for s,c,cn in S: print('order',s,'core',list(c),'survivors (original labels, in order)',cn)
print('cores agree:',len({(c,tuple(cn)) for s,c,cn in S})==1, ' core.py min/max:',core(E,min)==core(E,max)==S[0][1])
