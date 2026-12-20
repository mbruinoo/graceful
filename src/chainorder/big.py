import sys, random, networkx as nx, subprocess, time
from orders import *
from run import pars
def solve(k,mode,cap):
    return int(subprocess.run(["./chain",str(mode),str(cap)],input="%d %s\n"%(len(k)+1," ".join(map(str,k))),capture_output=True,text=True).stdout.split()[0])
n=int(sys.argv[1]); cnt=int(sys.argv[2]); cap=int(sys.argv[3]); rules=sys.argv[4].split(",")
for r in rules:
    t0=time.time(); ok=bad=0; undec=0; firstroot=[]; usedD=0; failseeds=[]
    for s in range(cnt):
        T=nx.random_labeled_tree(n,seed=1000*n+s); adj=[sorted(T[v]) for v in range(n)]
        os_=R(adj,r); res=None; tried=0
        for o in os_:
            tried+=1; k=pars(adj,o); x=solve(k,1,cap)
            if x==1: res=1; break
            y=solve(k,2,cap)
            if y==1: res=1; usedD+=1; break
            if y==2: res=2 if res is None else res
            elif res is None: res=0
        if res==1: ok+=1; firstroot.append(tried)
        elif res==2: undec+=1
        else: bad+=1; failseeds.append(s)
    print("n=%d rule=%s trees=%d built=%d exhausted_all_roots=%d undecided=%d  (D needed on first success: %d; roots tried mean %.1f) failseeds=%s  %.0fs"%(n,r,cnt,ok,bad,undec,usedD,sum(firstroot)/max(1,len(firstroot)),failseeds[:5],time.time()-t0),flush=True)
