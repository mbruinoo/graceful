# mix.py b tmax out : block with b legs of 3 and any number a of legs of 2.  Nest i + j = s with the even one next to q, s odd; if the number of slots is odd the top
# slot stays outside the nest.  Patch in windows at the ends and the centre only (grid T = 4 adds a window at one quarter).  A length may only be used by a leg whose length grows
# alike when the block grows by T/2 legs of 2 ... (K -> K + T).  JSON lines.
# Side result only (WRITEUP.md, dead ends): found for b = 2, t <= 5, none for t = 6..10.  The output was not checked by a second program.
import sys,json; from ortools.sat.python import cp_model
from concurrent.futures import ProcessPoolExecutor,as_completed
def solve(b,t,a,T,w,limit=12,keep=False,cw=None):
    M=2*a+3*b; odd=M%2; s=M+2*t+1-odd; zs={}; L={}; W=[]
    for z in range(T//2+1):
        c=s*z//T; W.append((t+1,2*t+w) if z==0 else (s//2-(cw or w),s//2) if 2*z==T else (c-w//2,c+w//2))
    if any(W[i][1]>=W[i+1][0] for i in range(len(W)-1)): return None
    if odd: zs[t+M]=T
    for l in range(1,M+1): L[l]=0 if l<s/2/T*1 else None
    used=set()
    for i in range(t+1,s//2+1):
        x=i if i%2==0 else s-i; d=s-2*i; h=[z for z,(p,q) in enumerate(W) if p<=i<=q]
        if h: z=h[0]; zs[i]=z; zs[s-i]=T-z; 
        else: used|={x,d}
    for i,z in zs.items():
        if i%2==0 and i<=M: L[i]=z
        if i<s/2: L[s-2*i]=T-2*z if s-2*i<=M else None
    free=[l for l in range(1,M+1) if l not in used]
    for l in free:
        if L[l] is None: L[l]=T if l>M-3 else None
        if L[l] is None: return None
    F=set(free); m=cp_model.CpModel(); cs={v:[] for v in zs}; cl={l:[] for l in free}; V={}; B=[]
    ln=lambda u,v:(abs(u-v), zs[max(u,v)]-zs[min(u,v)])
    okl=lambda p:p[0] in F and L[p[0]]==p[1]
    for x in zs:
        if not okl((x,zs[x])): continue
        for y in zs:
            if x==y: continue
            d=ln(x,y)
            if not okl(d) or d[0]==x: continue
            v=m.NewBoolVar(''); V[x,y]=v
            for k in (x,y): cs[k].append(v)
            for l in (x,d[0]): cl[l].append(v)
            for z in zs:
                if z in (x,y): continue
                e=ln(y,z)
                if not okl(e) or e[0] in (x,d[0]): continue
                v=m.NewBoolVar(''); V[x,y,z]=v; B.append(v)
                for k in (x,y,z): cs[k].append(v)
                for l in (x,d[0],e[0]): cl[l].append(v)
    if not all(cs.values()) or not all(cl.values()): return None
    for v in list(cs.values())+list(cl.values()): m.AddExactlyOne(v)
    m.Add(sum(B)==b)
    if keep: m.Maximize(sum(v for k,v in V.items() if len(k)==2 and k[0]+k[1]==s))
    z=cp_model.CpSolver(); z.parameters.num_workers=1; z.parameters.max_time_in_seconds=limit
    r=z.Solve(m)
    return dict(b=b,t=t,a=a,T=T,s=s,windows=W,legs=[k for k,v in V.items() if z.Value(v)]) if r in (2,4) else 'INF' if r==3 else None
def go(p):
    b,t,r,T=p; st=[]
    for w in (3,4,5,6):
        a=T//2*(2*t+2*w)+2*T; a+=(r-a)%T; x=solve(b,t,a,T,w); 
        if isinstance(x,dict): return p,x
        st.append(x)
    return p,st
if __name__=='__main__':
    b,tm=int(sys.argv[1]),int(sys.argv[2])
    with ProcessPoolExecutor(4) as ex, open(sys.argv[3],'a') as o:
        for g in as_completed([ex.submit(go,(b,t,r,T)) for t in range(tm+1) for T in (2,) for r in range(T)]):
            p,x=g.result()
            if isinstance(x,dict): o.write(json.dumps(x,separators=(',',':'))+'\n'); print(p,'a0',x['a'],len(x['legs']),[l for l in x['legs'] if len(l)==3],flush=True)
            else: print(p,x,flush=True)
