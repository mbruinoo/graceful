# usage: run.py k R0 kind seed... ; builds a tree by build.py and pipes it into final_check
import sys, random, subprocess, struct, traceback, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as Bd
CHECK=os.environ.get('CHECK','/tmp/claude-0/s/074123118019/scratchpad/final_check')
def mktree(rng,kind,B1,B2,dmax,R0,w):
    nodes={}; st=[]; T1=set(); T2=set()
    def new(T,d):
        i=len(nodes); nodes[i]=d; T.add(i); return i
    def part(T,B,need):
        br=[]
        for _ in range(B):
            d=rng.randint(3,dmax); v=new(T,d)
            if br:
                c=[u for u in br if free[u]>0]; u=rng.choice(c); st.append([u,v,0]); free[u]-=1; free[v]=d-1
            else: free[v]=d
            br.append(v)
        return br
    free={}
    b1=part(T1,B1,1); b2=part(T2,B2,1)
    e1=rng.choice([u for u in b1 if free[u]>0]); free[e1]-=1
    if B2: e2=rng.choice([u for u in b2 if free[u]>0]); free[e2]-=1
    else: e2=new(T2,1)
    for T,br in ((T1,b1),(T2,b2)):
        for u in br:
            while free[u]>0:
                v=new(T,1); st.append([u,v,0]); free[u]-=1
    st.append([e1,e2,0]); H=len(st)-1
    # lengths
    legs=[i for i,s in enumerate(st) if i!=H and (nodes[s[0]]==1 or nodes[s[1]]==1)]
    inner=[i for i,s in enumerate(st) if i!=H and i not in legs]
    if kind=='Y':   # legs long (lenders), inner stretches short
        nl=max(1,len(legs)); longset=set(legs); 
        longset=set(rng.sample(legs,min(len(legs),3 if w<100 else 5)))
    else:
        ns=len(st)
        longset=set(rng.sample(range(ns-1),(rng.randint(1,2) if w<100 else min(ns-1,rng.randint(4,6))) if w>50 else 0))
    for i in range(len(st)-1):
        if i in longset: mu=rng.uniform(6.5,8) if w<100 else rng.uniform(12,14)
        else:
            lo,hi=rng.choice([(0.12,0.7),(0.77,1.2),(1.3,2.2),(2.3,4),(4,5.9)] if rng.random()<1 else [])
            if w<50: lo,hi=rng.choice([(0.5,0.7),(0.77,1.2),(1.3,2.2),(2.3,3)])
            mu=rng.uniform(lo,hi)
        st[i][2]=int(2*mu*R0)+rng.randint(0,1)
    rest=R0*w-sum(s[2] for s in st)
    if rest<max([s[2] for s in st]+[(25 if w>50 else 8)*R0]): return None
    st[H][2]=rest+int(R0*0.3)
    return (nodes,st,T1,T2,H)
def quiet(p):
    try: p.stdin.close()
    except Exception: pass
def run(k,R0,kind,seed,B1,B2,dmax,gmax=3):
    rng=random.Random(seed); w=3**k
    tree=mktree(rng,kind,B1,B2,dmax,R0,w)
    if tree is None: return 'notree'
    nodes,st,T1,T2,H=tree
    p=subprocess.Popen([CHECK],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    N=sum(s[2] for s in st)
    p.stdin.write(struct.pack('qq',N,len(st))+b''.join(struct.pack('qqq',*s) for s in st))
    t=time.time()
    try:
        Bd.build(seed,tree,k,p.stdin,gmax=gmax,log=sys.stderr)
    except Bd.Fail as ex:
        p.kill(); p.wait(); quiet(p); return 'stop: '+str(ex)
    except BrokenPipeError:
        return 'checker: '+p.stdout.read().decode()
    except Exception:
        p.kill(); p.wait(); return 'ERROR '+traceback.format_exc()[-900:]
    p.stdin.close(); o=p.stdout.read().decode(); p.wait()
    kinds=(sum(1 for v in T1 if nodes[v]>=3),sum(1 for v in T2 if nodes[v]>=3))
    return o.strip()+f"  [branch nodes {kinds}, stretches {len(st)}, {time.time()-t:.0f}s]"
if __name__=='__main__':
    k,R0,kind,B1,B2,dmax=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
    ok=0; want=int(sys.argv[9]) if len(sys.argv)>9 else 3
    for seed in range(int(sys.argv[7]),int(sys.argv[8])):
        r=run(k,R0,kind,seed,B1,B2,dmax,gmax=1 if k==3 else 3)
        if r!='notree': print(seed,r,flush=True)
        if r.startswith('OK'): ok+=1
        if ok>=want: break
        if r.startswith('ERROR'): break
