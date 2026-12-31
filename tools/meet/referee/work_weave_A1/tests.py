import sys,random,time,traceback,collections
sys.path.insert(0,__file__.rsplit('/',1)[0])
from build import *
ctx=Ctx(4); w=ctx.w
ctx.Ks=2*27*6; ctx.Ke=2*27*(ctx.q+1)
def star(d,legs): return [(0,i+1,l) for i,l in enumerate(legs)]
def dstar(mid,A,B): return [(0,1,mid)]+[(0,2+i,l) for i,l in enumerate(A)]+[(1,2+len(A)+i,l) for i,l in enumerate(B)]
def lens(spec,N,rng):
    """spec: list of parities; lengths spread unevenly around N/m"""
    m=len(spec); base=[rng.uniform(.8,1.25) for _ in spec]; t=sum(base)
    out=[2*int(N*b/t/2)+p for b,p in zip(base,spec)]
    return out
N0=1_250_000
CASES={
 's3_eee':(star,3,[0,0,0]), 's3_ooo':(star,3,[1,1,1]), 's3_eoo':(star,3,[0,1,1]), 's3_eeo':(star,3,[0,0,1]),
 's4_eeee':(star,4,[0]*4), 's4_oooe':(star,4,[1,1,1,0]),
 's5_eeeee':(star,5,[0]*5), 's5_odd':(star,5,[1]*5), 's5_b3':(star,5,[0,1,1,1,0]),
 'd33_even':('d',[0],[0,0],[0,0]), 'd33_oddmid':('d',[1],[0,0],[0,0]), 'd33_mix':('d',[0],[0,1],[1,1]), 'd33_mix2':('d',[1],[1,1],[0,1]),
 'd34_a':('d',[0],[0,0],[0,0,0]), 'd34_b':('d',[1],[0,1],[1,0,0]),
 's5_ab1':(star,5,[0,0,0,1,1]),'s5_ab2':(star,5,[0,0,0,0,1]),'s5_ab3':(star,5,[0,0,1,1,1]),
 's6_e':(star,6,[0]*6),'s7_e':(star,7,[0]*7),'d53_even':('d',[0],[0,0,0,0],[0,0]),
}
def mk0(name,seed,N=N0):
    rng=random.Random(seed); c=CASES[name]
    if c[0]=='d':
        par=c[1]+c[2]+c[3]; L=lens(par,N,rng); return dstar(L[0],L[1:1+len(c[2])],L[1+len(c[2]):])
    return star(c[1],lens(c[2],N,rng))
def mk(name,seed,N=N0,target_s=3):
    sh=mk0(name,seed,N)
    adj=collections.defaultdict(list)
    for i,(u,v,l) in enumerate(sh): adj[u].append((v,i)); adj[v].append((u,i))
    deg={v:len(adj[v]) for v in adj}
    colr={sh[0][0]:0}; st=[sh[0][0]]
    while st:
        x=st.pop()
        for y,i in adj[x]:
            if y not in colr: colr[y]=(colr[x]+sh[i][2])%2; st.append(y)
    centre,z1,z2,owner,pairs,have=lemma3(deg,colr,random.Random(seed))
    inpair={v for p in pairs for v in p}
    bsum=sum(sum(colr[x]!=colr[v] for x in have[v]) for v in deg if deg[v]>=3 and v!=centre and v not in inpair)
    N_=sum(l for *_,l in sh); Fm=2*ctx.q*(ctx.q+1)
    s=((N_-2*Fm-bsum)*pow(2,-1,w))%w
    i=max(range(len(sh)),key=lambda i:sh[i][2])
    u,v,l=sh[i]; sh[i]=(u,v,l-2*(s-target_s))
    return sh
if __name__=='__main__':
    t0=time.time()
    for a in sys.argv[1:]:
        p=a.split(':'); name,seed=p[0],int(p[1]); N=int(p[2]) if len(p)>2 else N0; ts=int(p[3]) if len(p)>3 else 3
        if time.time()-t0>500: print("stop before",a); break
        sh=mk(name,seed,N,ts)
        print(name,seed,[l for *_,l in sh],end=' ',flush=True)
        try: run(ctx,sh,seed)
        except Fail as e: print("BUILDER STOP",e)
        except AssertionError as e:
            tb=traceback.extract_tb(e.__traceback__)[-1]; print("ASSERT",e,tb.lineno,tb.line)
