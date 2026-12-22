"""Big random branches (at most 3 edges at a node): for every slot balance allows (one of each mirror pair),
search for (1) any line with the root there, (2) a line with a corner leaf (outer corner on t, or outer corner on
the mirror slot f-1-t, i.e. the inner corner on t).  Search: corner.cpp (randomised, every line checked)."""
import sys,random,subprocess,time
sys.path.insert(0,'.')
from gen3 import rand
from balance3 import allowed
from brk import sides
n=int(sys.argv[1]); k=int(sys.argv[2]); LIM=sys.argv[3]; TR=sys.argv[4]; seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
R=random.Random(seed); req=[]
for _ in range(k):
    nm=rand(n,R); f,g=sides(nm); A=allowed(nm)
    for t in A:
        if t<=f-1-t: req.append((nm,t,f))
def run(lines,corner):
    env={'CORNER':'1' if corner else '0'}
    p=subprocess.run([__import__('os').environ.get('CORNER_BIN','./corner'),LIM,TR],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=env)
    return [int(L.split()[2]) for L in p.stdout.strip().split('\n')]
t0=time.time()
plain=run(['%s %d'%(nm,t) for nm,t,f in req],False)
c1=run(['%s %d'%(nm,t) for nm,t,f in req],True)
c2=run(['%s %d'%(nm,f-1-t) for nm,t,f in req],True)
P=sum(1 for x in plain if x==1); C=sum(1 for a,b in zip(c1,c2) if a==1 or b==1)
none=sum(1 for x in plain if x==2)
both=sum(1 for x,a,b in zip(plain,c1,c2) if x==1 and not(a==1 or b==1))
print('n',n,'branches',k,'allowed slots (one per mirror pair)',len(req),'| line found',P,'| proved impossible',none,'| corner-leaf line found',C,'| plain found but corner not',both,'| %.0fs'%(time.time()-t0))
for (nm,t,f),x,a,b in zip(req,plain,c1,c2):
    if x!=1 or not(a==1 or b==1): print('  ',nm,t,'plain',x,'corner',a,b)
