# fchk.py [B]< "TREE time FOUND slots": plain check of fsat lines from the definition: graceful, v on 0, and for every branch type at v (> 1 node) with >= B copies some 1 or 2 copies such that the blow-ups with t = 2..6 copies are graceful trees
import sys
from itertools import combinations
def parse(s):
    par=[];st=[]
    for c in s:
        if c=='(': par.append(st[-1] if st else -1);st.append(len(par)-1)
        else: st.pop()
    return par
def code(par,u): return '('+''.join(sorted(code(par,i) for i in range(len(par)) if par[i]==u))+')'
def sub(par,u): return [u]+[z for i in range(len(par)) if par[i]==u for z in sub(par,i)]
def blow(par,p,D,t):
    m=len(par);order=sorted(range(m),key=lambda u:p[u]);st={};q=0
    for u in order: st[u]=q;q+=t if u in D else 1
    L=[]
    for u in range(1,m):
        w=par[u]
        if u in D and w in D: L+=[abs(st[u]+i-st[w]-(t-1-i)) for i in range(t)]
        elif u in D: L+=[abs(st[u]+i-st[w]) for i in range(t)]
        else: L.append(abs(st[u]-st[w]))
    return sorted(L)==list(range(1,q))
B=int(sys.argv[1]) if len(sys.argv)>1 else 4;n=bad=0
for l in sys.stdin:
    w=l.split()
    if 'FOUND' not in w: continue
    par=parse(w[0]);p=list(map(int,w[w.index('FOUND')+1:]));n+=1;ok=p[0]==0 and sorted(p)==list(range(len(par))) and blow(par,p,set(),1);T={}
    for i in range(1,len(par)):
        if par[i]==0: T.setdefault(code(par,i),[]).append(i)
    for c,us in T.items():
        if c=='()' or len(us)<B: continue
        ok&=any(all(blow(par,p,set(z for u in S for z in sub(par,u)),t) for t in range(2,7)) for k in (1,2) for S in combinations(us,k))
    if not ok: bad+=1;print('BAD',l[:150])
print(n,'lines checked,',bad,'bad')
