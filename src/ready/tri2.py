# tri2.py SEC TIME : follow-up to tri.py.  For the places not covered yet, ask for lines at small places from which one or two known directions lead there.
import sys,os; sys.path.insert(0,'src/ready'); from tri import *
T=Tri(); T0=time.time(); dirs=__import__('collections').Counter()
def load(f):
    for l in open(f):
        c,x=l.rstrip().split(' |')
        if re.sub(r'\d','',c)==code:
            T.add(x)
load('src/ready/out/skel5.txt'); load(W)
for c in T.C:
    for g in c[3]: dirs[g]+=1
D=[g for g,_ in dirs.most_common(40)]; print('directions',D[:20],'time %.0f'%(time.time()-T0),flush=True)
OUT='src/ready/out/tri2.txt'; tried={}
if os.path.exists(OUT): load(OUT)
extra=[]
while time.time()-T0<float(sys.argv[2]):
    h=[q for q in T.grid(TOP) if q[0]<=q[1]]
    if not h:
        z=T.hole(); print('z3',z,flush=True)
        if z[1] is None: break
        h=[z[1]]
    print('holes',len(h),h[:5],'cones',len(T.C),'%.0f'%(time.time()-T0),flush=True)
    P={}
    for q in h[:4]:
        for g,f in itertools.combinations_with_replacement(D,2):
            for i in range(0,30):
                a=tuple(q[t]-2*i*g[t] for t in range(3))
                if min(a[t]-U0[t] for t in range(3))<0: break
                for j in ([0] if f==g else range(0,30)):
                    b=tuple(a[t]-2*j*f[t] for t in range(3))
                    if min(b[t]-U0[t] for t in range(3))<0: break
                    if sum(b)<=int(os.environ.get("SMALL","40")): P[b]=min(P.get(b,99),sum(b))
    L=sorted(P,key=lambda b:(tried.get(b,0)*4+sum(b)+random.random()*6))[:int(os.environ.get("ASK","14"))]
    for b in L: tried[b]=tried.get(b,0)+1
    o=subprocess.run(['src/ready/out/gline4',sys.argv[1],str(random.randrange(99991))],input='\n'.join(f'(0({a})({b})[0({c})])' for a,b,c in L),capture_output=True,text=True,env={**os.environ,'DM':'4'}).stdout
    open(OUT,'a').write(o)
    for l in o.splitlines(): T.add(l.split(' |')[1])
