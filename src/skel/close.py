# close.py LINES OUTDIR TL SKELETON : z3 names leaf numbers in no cone, a search is aimed there and at smaller leaf numbers under it, repeat.  Writes OUTDIR/<skeleton>.txt when ALL leaf numbers are done.
import sys,re,os,random,subprocess,time; sys.path[:0]=['src/ready','src/skel']; from prove import *
src,od,TL,k=sys.argv[1:5]; TL=float(TL); T0=time.time(); R=random.Random(k); os.makedirs(od,exist_ok=True)
rows=dirs(sorted({' |'.join(l.rstrip('\n').split(' |')[:2]) for f in src.split(',') if os.path.exists(f) for l in open(f) if re.sub(r'\d','',l.split(' |')[0])==k})); P=Prover(k,rows); new=[]; asks=0; tries=0; last=None; fr=P.fr; d=len(fr); seen=set(rows); msg='time'
def look(q,sec):
    n=sum(q)+len(P.K); o=subprocess.run(['src/ready/out/gline',str(sec),str(R.randrange(99991))],input='\n'.join(P.text(t) for t in q0)+'\n',capture_output=True,text=True,env={**os.environ,**({'DM':'1'} if n<30 else {})}).stdout.splitlines(); return o
while time.time()-T0<TL:
    r,n,h=P.run(min(30,TL-(time.time()-T0)))
    if r: msg='ALL leaf numbers'; break
    if r is None: msg='z3 slow'; 
    if r is None: break
    tries=tries+1 if h==last else 0; last=h
    if tries>25: msg='stuck'; break
    q0=[h]
    for _ in range(3+tries//4):    # smaller leaf numbers under h: take off even numbers, or the same number at two nodes
        q=list(h)
        for i in range(d):
            m=P.mn[fr[i]]
            if R.random()<.75: q[i]=max(m+(q[i]-m)%2,q[i]-2*R.randrange(0,1+max(0,(q[i]-m)//2)))
        if R.random()<.5 and d>1:
            i,j=R.sample(range(d),2); t=R.randrange(0,1+min(q[i]-P.mn[fr[i]],q[j]-P.mn[fr[j]])); q[i]-=t; q[j]-=t
        q0.append(tuple(q))
    q0=list(dict.fromkeys(q0)); o=look(h,.3+.1*tries); asks+=len(q0); dr=[x for x in dirs(o) if x not in seen]; seen.update(dr); Q=Prover(k,dr); P.L=sorted(P.L+Q.L,key=lambda t:(-len(t[1]),sum(t[0]))); 
if msg.startswith('ALL'):
    U=list(dict.fromkeys((u[3],tuple(w for _,w in u[4])) for u in P.used)); open(f'{od}/{k}.txt','w').write(''.join(u[0]+' | '+' ; '.join(u[1])+'\n' for u in U))
print(k,msg,'cones',len(P.used),'lines',len({u[3] for u in P.used}),'asked',asks,'last',P.text(last) if last else '','%.0f s'%(time.time()-T0),flush=True)
