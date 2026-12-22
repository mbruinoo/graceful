"""Random branches with at most 3 edges at a node; every slot that balance allows (one of each mirror pair):
SAT asked for a line with a corner leaf; if none (or time out), for any line.  Prints counts and the open cases."""
import sys,random,time
sys.path.insert(0,'.')
from gen3 import rand
from balance3 import allowed
from brk import sides
from satline import solve
n=int(sys.argv[1]); k=int(sys.argv[2]); TO=float(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
R=random.Random(seed); tot=cor=line=none=to=0; t0=time.time(); notes=[]
for _ in range(k):
    nm=rand(n,R); f,g=sides(nm)
    for t in allowed(nm):
        if t>f-1-t: continue
        tot+=1
        r=solve(nm,t,True,TO)
        if r not in (None,'timeout'): cor+=1; continue
        r2=solve(nm,t,False,TO)
        if r2 is None: none+=1; notes.append((nm,t,'no line at all (proved)',r))
        elif r2=='timeout': to+=1; notes.append((nm,t,'open',r))
        else: line+=1; notes.append((nm,t,'line without corner leaf','corner: '+('proved none' if r is None else 'timeout')))
    print('#',nm,'slots so far',tot,'corner',cor,'line',line,'none',none,'open',to,flush=True)
print('n',n,'branches',k,'allowed slots (one per mirror pair)',tot,'| corner-leaf line',cor,'| line but no corner-leaf line found',line,'| no line (proved)',none,'| open',to,'| %.0fs'%(time.time()-t0))
for x in notes: print('  ',*x)
