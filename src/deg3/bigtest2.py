"""Big random branches, at most 3 edges at a node.  For every slot balance allows (one of each mirror pair):
find a line with the root there by src/slots/one.cpp (an independent randomised search), check it from the
definition, and ask whether it has a corner leaf (a non-root leaf at an end of the edge of sum 0 or of sum n-2).
When it has none, ask corner.cpp for a line that has one."""
import sys,random,subprocess,time
sys.path.insert(0,'.')
from gen3 import rand
from balance3 import allowed
from brk import sides,parse
n=int(sys.argv[1]); k=int(sys.argv[2]); LIM=sys.argv[3]; TR=int(sys.argv[4]); seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
R=random.Random(seed); req=[]; trees=[]
for _ in range(k):
    nm=rand(n,R); f,g=sides(nm); A=allowed(nm); trees.append(nm)
    for t in A:
        if t<=f-1-t: req.append((nm,t,f))
def valid(nm,pos):
    par,dep=parse(nm); m=len(par)
    s=sorted(pos[v]+pos[par[v]] for v in range(1,m))
    if s!=list(range(m-1)): return False
    for c in (0,1):
        q=sorted(pos[v] for v in range(m) if dep[v]%2==c)
        if q!=list(range(len(q))): return False
    return True
def corner_leaf(nm,pos):
    par,dep=parse(nm); m=len(par); deg=[0]*m
    for v in range(1,m): deg[v]+=1; deg[par[v]]+=1
    for v in range(1,m):
        s=pos[v]+pos[par[v]]
        if s in (0,m-2) and ((deg[v]==1) or (deg[par[v]]==1 and par[v]!=0)): return True
    return False
t0=time.time(); found={}
todo=list(range(len(req)))
for tr in range(TR):
    if not todo: break
    lines=[]
    for i in todo:
        nm,t,f=req[i]; par,_=parse(nm)
        lines.append('%d %d %d %s'%(i,len(par),t,' '.join(map(str,par[1:]))))
    # one.cpp seeds its own generator; vary by permuting? run again with a different limit
    out=subprocess.run(['/tmp/claude-0/s/434011510424/scratchpad/one',str(int(LIM)*(tr+1)),'1'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.strip().split('\n')
    for L in out:
        p=L.split(); i=int(p[0]); r=int(p[2])
        if r==1:
            pos=list(map(int,p[3:])); nm=req[i][0]
            assert valid(nm,pos) and pos[0]==req[i][1]
            found[i]=pos
    todo=[i for i in todo if i not in found]
nc=[i for i in found if not corner_leaf(req[i][0],found[i])]
# for found lines without corner leaf, ask corner.cpp (outer corner on t, or on the mirror slot)
cl=[]
for i in nc:
    nm,t,f=req[i]; cl.append('%s %d'%(nm,t)); cl.append('%s %d'%(nm,f-1-t))
cres=[]
if cl:
    o=subprocess.run(['/tmp/claude-0/s/434011510424/scratchpad/corner','2000000','5'],input='\n'.join(cl)+'\n',capture_output=True,text=True,env={'CORNER':'1'}).stdout.strip().split('\n')
    cres=[int(L.split()[2]) for L in o]
fixed=sum(1 for j in range(len(nc)) if cres[2*j]==1 or cres[2*j+1]==1)
print('n',n,'branches',k,'allowed slots (one per mirror pair)',len(req),'| line found',len(found),
      '| found line has a corner leaf',len(found)-len(nc),'| corner leaf found by second search',fixed,'of',len(nc),'| %.0fs'%(time.time()-t0))
for i in todo: print('   not found:',req[i][0],req[i][1])
for j,i in enumerate(nc):
    if not(cres[2*j]==1 or cres[2*j+1]==1): print('   no corner leaf found:',req[i][0],req[i][1])
