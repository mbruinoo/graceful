# fill.py FILE_OF_SKELETONS WORKFILE SEC TOPS TIMELIMIT [START_LINES..] : find lines until the box of leaf numbers up to TOP is full, for each TOP in TOPS (comma list), clean sets of up to 6 leaves.
import sys,os,re,subprocess,time,random
sk,W,sec,tops,TL=sys.argv[1],sys.argv[2],float(sys.argv[3]),[int(x) for x in sys.argv[4].split(',')],float(sys.argv[5]); T0=time.time(); O='src/skel/out/'
want=[l.strip() for l in open(sk)]; st=lambda c: re.sub(r'\d','',c); lines=set(); R=random.Random(1)
for f in [W]+sys.argv[6:]:
    if os.path.exists(f):
        for l in open(f):
            q=l.rstrip().split(' |')
            if len(q)>1 and st(q[0]) in want: lines.add(q[0]+' |'+q[1])
D={}   # line -> its dirs row
def dirs(L):
    L=[l for l in L if l not in D]
    if L:
        o=subprocess.run([O+'dirs','6'],input='\n'.join(L)+'\n',capture_output=True,text=True).stdout.splitlines(); assert len(o)==len(L),(len(o),len(L))
        for a,b in zip(L,o): D[a]=b
def holes(top,mp):
    r=subprocess.run([O+'holes',str(top),str(mp)],input='\n'.join(D.values())+'\n',capture_output=True,text=True,env={**os.environ,'ALL':sk}).stdout; H={}
    for l in r.splitlines(): w=l.split(); H[w[0]]=(int(w[4]),w[8:])
    return H
dirs(sorted(lines)); tried={}
for top in tops:
    k=0
    while time.time()-T0<TL:
        H=holes(top,400); op={c:h for c,h in H.items() if h[0]}
        if k%5==0 or not op: print('%5.0f s  top %d open %d of %d holes %d lines %d'%(time.time()-T0,top,len(op),len(H),sum(h[0] for h in op.values()),len(D)),flush=True)
        if not op: break
        k+=1; ask=[]
        for c,(n,h) in op.items():
            h.sort(key=lambda q:tried.get(q,0)*4+sum(map(int,re.findall(r'\d+',q)))); p=h[:4]+R.sample(h,min(2,len(h)))
            for q in set(p): tried[q]=tried.get(q,0)+1; ask.append(q)
        o=subprocess.run(['src/ready/out/gline',str(sec*(1+k//8)),str(R.randrange(99991))],input='\n'.join(ask),capture_output=True,text=True,env={**os.environ,'DM':'1'}).stdout.splitlines(); new=[l for l in o if l not in D]
        dirs(new)
        with open(W,'a') as f: f.write(''.join(l+'\n' for l in new))
    else: print('out of time at top',top,'open:',' '.join(f'{c}:{n}' for c,(n,_) in op.items())); break
