"""Joining two three-leg spiders (no outside theorem): first half alpha with 0 on the centre, second graceful with 0 on
the centre.  Also the twelve labellings of src/largetrees/twelve.py, recounted here, the 18, and controls."""
import itertools,random,subprocess,ast
from core import *
from small import alpha_labels,graceful0
from points import find
def inside_out(edges,f):
    lam=max(min(f[u],f[v]) for u,v in edges); n=len(f)
    return [lam-x if x<=lam else n+lam-x for x in f],lam
def glue(t1,t2,f1,g,wshift=0):
    e1,c1,_=spider(t1); e2,c2,_=spider(t2); n=len(c1); m=len(c2)
    f,lam=inside_out(e1,f1); assert graceful(e1,f) and is_alpha(e1,f) and f[0]==lam
    lab=[x if x<=lam else x+m-1 for x in f]+[lam+g[v]+wshift for v in range(1,m)]
    mp=lambda v:0 if v==0 else n+v-1
    edges=e1+[(mp(u),mp(v)) for u,v in e2]
    return graceful(edges,lab)
out=subprocess.run(['python3','-B',ROOT+'/src/largetrees/twelve.py'],capture_output=True,text=True,timeout=100).stdout
tw={}
for line in out.splitlines():
    if 'centre 0:' in line:
        t,l=line.split(' centre 0: '); t=ast.literal_eval(t); l=ast.literal_eval(l)
        e=spider(t)[0]; assert graceful(e,l) and l[0]==0; tw[t]=l
print('twelve.py: labellings recounted from the definition:',len(tw),'same list:',sorted(tw)==TWELVE)
def cen0(t):
    if t in TWELVE: return tw[t]
    return al(t)
rng=random.Random(3); n=0
pool=[t for t in itertools.combinations_with_replacement(range(1,10),3) if t not in TWELVE]
F={}
def al(t):
    if t not in F: F[t]=find(t) or alpha_labels(t)
    return F[t]
for t2 in TWELVE:
    for t1 in pool[::9]: assert glue(t1,t2,al(t1),tw[t2]); n+=1
for _ in range(1500):
    t1,t2=rng.choice(pool),rng.choice(pool); assert al(t1) and al(t2); assert glue(t1,t2,al(t1),al(t2)); n+=1
print('glued and checked:',n,'(each of the twelve as second half included)')
bad=sum(not glue(t1,TWELVE[0],al(t1),tw[TWELVE[0]],1) for t1 in pool[:50])
e=spider((1,2,2))[0]
g1=[x for x in tw[(1,2,2)]]; 
print('control, second half shifted by one: rejected',bad,'of 50')
e1=spider((5,6,7))[0]; f=al((5,6,7))[:]; f[1],f[2]=f[2],f[1]; print('control, two labels swapped: rejected',not graceful(e1,f))
ks,order,bd=(1,1,1),[(2,0),(1,0),(0,0)],(2,1,0)
