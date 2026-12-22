# starts.py S : v carries bare legs A (each of 2 or more nodes, S nodes in all at most) and any number of leaves, and a path of m nodes ending in q.
# Exact: for which m = 1..10 is there a line with v on 0, a throat, and q at depth 0 or 1?  By the 3-node ring, m gives m+3, so a set is settled for all m from the first
# point where the last three m all work.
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
    P=subprocess.run(['timeout','50','out/shallow'],input='\n'.join(x+' 1' for x in L[i::4]),capture_output=True,text=True)
    for l in P.stdout.splitlines(): n,t,b=l.split(); res[nm[n]]=int(b)
th=[Thread(target=run,args=(i,)) for i in range(4)]; [x.start() for x in th]; [x.join() for x in th]
ok=[]
for p in A:
    r=[res.get((p,m)) for m in range(1,11)]; w=[m for m in range(1,11) if r[m-1] is not None and r[m-1]>=0]; reach=set(w)
    for m in w: reach|=set(range(m,200,3))
    miss=[m for m in range(1,200) if m not in reach]; ok.append((p,miss)) 
    print('legs',p or 'none','works at m =',w,' missing for ever:' if len(miss)>20 else ' missing m:',miss[:6], 'open m:' if None in r or -2 in r else '',[m for m in range(1,11) if r[m-1] in (None,-2)])
