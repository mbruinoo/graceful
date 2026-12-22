# hubcp.py SEC [PROCS] < trees with y marked []: finder for few inner nodes and big hubs.  Draw random slots for the inner nodes and y, then ask CP-SAT to deal the
# free slots to the hubs (each slot one hub, each length once, right number of leaves per hub; y must come off alone).  Complete for fixed inner slots; over all a finder.
# Output as w3beam: TREE time FOUND slots (node order of the code) | OPEN
import sys,os,random,time; from ortools.sat.python import cp_model; from multiprocessing import Pool
def parse(s):
    st=[];par=[];mk=-1
    for c in s:
        if c in '([':
            if c=='[': mk=len(par)
            par.append(st[-1] if st else -1); st.append(len(par)-1)
        else: st.pop()
    return par,mk
def job(a):
    s,sec=a; par,mk=parse(s); n=len(par); N=n-1; K=[[] for _ in par]; t0=time.time(); R=random.Random(s+os.getenv("SEED",""))
    for i in range(1,n): K[par[i]].append(i)
    P=par[mk]; inner=[i for i in range(1,n) if K[i]]; lv={u:[c for c in K[u] if not K[c] and c!=mk] for u in [0]+inner}; lv={u:c for u,c in lv.items() if c}; tries=0
    while time.time()-t0<sec:
        tries+=1; pos={0:0}; used={0}; L=set(); 
        ys=R.randint(1,N); ps=R.choice([1,2,3,4,N,N-1,N-2,N-3,N-4]) if R.random()<.8 else R.randint(1,N); d=abs(ps-ys)
        if not d: continue
        used|={ys,ps}; L.add(d); ok=True; cov=lambda a,b:(min(a,b)<ys<max(a,b))==(abs(a-b)>d)
        for u in inner:
            q=pos[par[u]]
            c=[ps] if u==P else [x for x in range(1,N+1) if x not in used]; c=[x for x in c if abs(x-q) not in L and cov(x,q)]
            if u!=P and R.random()<.95: c=[x for x in c if x<8 or x>N-8] or c     # inner nodes like the ends
            if not c: ok=False; break
            x=R.choice(c); pos[u]=x; used.add(x); L.add(abs(x-q))
        if not ok: continue
        free=[x for x in range(1,N+1) if x not in used]; m=cp_model.CpModel(); byL={l:[] for l in range(1,N+1) if l not in L}; H={u:[] for u in lv}; V={}
        for x in free:
            o=[]
            for u in lv:
                l=abs(x-pos[u])
                if l in byL and cov(x,pos[u]): b=m.NewBoolVar(''); V[x,u]=b; o.append(b); byL[l].append(b); H[u].append(b)
            if not o: ok=False; break
            m.AddExactlyOne(o)
        if not ok or any(not b for b in byL.values()): continue
        for b in byL.values(): m.AddExactlyOne(b)
        for u in lv: m.Add(sum(H[u])==len(lv[u]))
        S=cp_model.CpSolver(); S.parameters.num_workers=1; S.parameters.max_time_in_seconds=1.0
        if S.Solve(m) in (2,4):
            X=[None]*n
            for u,x in pos.items(): X[u]=x
            X[mk]=ys
            for u in lv:
                g=[x for x in free if (x,u) in V and S.Value(V[x,u])]
                for c,x in zip(lv[u],g): X[c]=x
            return f"{s} {time.time()-t0:.2f}s FOUND "+' '.join(map(str,X))
    return f"{s} {sec}s OPEN tries {tries}"
if __name__=='__main__':
    sec=float(sys.argv[1])
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4) as p:
        for r in p.imap_unordered(job,[(s,sec) for s in sys.stdin.read().split()]): print(r,flush=True)
