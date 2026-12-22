# depth.py S : least depth (0..9) q can have, exact, for two or more bare legs A on v and a path of m nodes ending in q (. = not run, - = none, ? = cap).
import sys,subprocess
from threading import Thread
def parts(n,hi):
    if n==0: yield (); return
    for k in range(min(n,hi),1,-1):
        for r in parts(n-k,k): yield (k,)+r
def leg(k): return '('*k+')'*k
def path(m): return '('*(m-1)+'[]'+')'*(m-1)
S=int(sys.argv[1]); A=[p for n in range(0,S+1) for p in parts(n,n)]; J=[(p,m) for p in A for m in range(1,11) if sum(p)+m<=S+9]
nm={('('+''.join(map(leg,p))+path(m)+')'):(p,m) for p,m in J}; L=list(nm); res={}
def run(i):
    P=subprocess.run(['timeout','50','out/shallow'],input='\n'.join(x+' 9' for x in L[i::4]),capture_output=True,text=True)
    for l in P.stdout.splitlines(): n,t,b=l.split(); res[nm[n]]=int(b)
th=[Thread(target=run,args=(i,)) for i in range(4)]; [x.start() for x in th]; [x.join() for x in th]
for p in A:
    if len(p)<2: continue
    print('legs',p,'least depth of q for m = 1..10:',' '.join('.' if res.get((p,m)) is None else '-' if res[p,m]==-1 else '?' if res[p,m]==-2 else str(res[p,m]) for m in range(1,11)),flush=True)
