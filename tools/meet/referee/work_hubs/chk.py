# Referee A: written from the text of src/blurred/BELOW_SQRT.md only. Stdlib.
import random, sys
from bisect import bisect_right

def piece(g, kind):
    """random tree on 0..g-1, root 0; returns parent list"""
    if kind=='path':  par=[None]+list(range(g-1))
    elif kind=='star': par=[None]+[0]*(g-1)                 # root = centre: root colour 1
    elif kind=='leafstar': par=[None,0]+[1]*(g-2)           # root = leaf: root colour g-1
    else: par=[None]+[random.randrange(v) for v in range(1,g)]
    return par

def build(g, hubs, kinds, mode='text'):
    """hubs: list of piece counts (>=1). kinds(i,D)->kind. Returns label list, edges, stats"""
    s=len(hubs); k=sum(hubs); n=1+s+k*g; N=k*g
    lab=[s-1-j if mode!='forward' else j for j in range(s)]+[n-1]
    root=s; edges=[(root,j) for j in range(s)]
    P=Q=l=0; i=0; base=s+1; Dlo=Dhi=0
    for j,c in enumerate(hubs):
        for _ in range(c):
            T=(P+j)/g; D=l-T; Dlo=min(Dlo,D); Dhi=max(Dhi,D)
            bottom = l*g < P+j
            if mode=='alternate': bottom = i%2==0
            par=piece(g,kinds(i,D))
            col=[0]*g
            for v in range(1,g): col[v]=1-col[par[v]]
            a=[v for v in range(g) if col[v]==0]; b=[v for v in range(g) if col[v]==1]
            random.shuffle(a); random.shuffle(b)
            lo,hi=(a,b) if bottom else (b,a)
            L=[0]*g
            for t,v in enumerate(lo): L[v]=s+P+t
            for t,v in enumerate(hi): L[v]=n-2-Q-t
            lab+=L; P+=len(lo); Q+=len(hi); l+=bottom; i+=1
            edges.append((j,base))
            edges+=[(base+par[v],base+v) for v in range(1,g)]
            base+=g
    return n,lab,edges,(Dlo,Dhi)

def verify(n,lab,edges):
    assert len(lab)==n and sorted(lab)==list(range(n)) and len(edges)==n-1
    # tree check
    f=list(range(n))
    def find(x):
        while f[x]!=x: f[x]=f[f[x]]; x=f[x]
        return x
    for u,v in edges:
        a,b=find(u),find(v); assert a!=b; f[a]=b
    lens=sorted(abs(lab[u]-lab[v]) for u,v in edges)
    E=max(abs(x-(r+1)) for r,x in enumerate(lens))
    Ee=max(abs(t-bisect_right(lens,t)) for t in range(n))
    assert E<=Ee
    return E,Ee

def degs(s,style):
    if style=='eq': c=random.randint(1,20); return [c]*s
    if style=='rand': return [random.randint(1,30) for _ in range(s)]
    if style=='skew': return [1]*(s-1)+[20*s]
    if style=='skew0': return [20*s]+[1]*(s-1)
    if style=='half': return [1]*(s//2)+[25]*(s-s//2)
    if style=='rhalf': return [25]*(s//2)+[1]*(s-s//2)
    if style=='one': return [1]*s
    if style=='heavy': return [int(random.paretovariate(1))  for _ in range(s)]

def adversary(mode):
    def f(i,D):
        if mode=='adv1': return 'star' if D<0 else 'leafstar'
        if mode=='adv2': return 'leafstar' if D<0 else 'star'
        if mode=='alt': return 'star' if (i//7)%2 else 'leafstar'
        if mode=='mix': return random.choice(['path','star','leafstar','tree'])
        return mode
    return f

random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
worst={}; cnt=0; DL=DH=0; nmax=0; bad=[]
KINDS=['path','star','leafstar','tree','adv1','adv2','alt','mix']
STY=['eq','rand','skew','skew0','half','rhalf','one','heavy']
def run(g,hubs,km):
    global cnt,DL,DH,nmax
    n,lab,edges,(lo,hi)=build(g,hubs,adversary(km))
    E,Ee=verify(n,lab,edges); cnt+=1; nmax=max(nmax,n); DL=min(DL,lo); DH=max(DH,hi)
    w=worst.get(g,(0,0)); worst[g]=(max(w[0],E),max(w[1],Ee))
    if Ee>g+8: bad.append((g,len(hubs),km,n,Ee))
# small exhaustive-ish sweep
for _ in range(20000):
    g=random.randint(2,9); s=random.randint(1,8)
    run(g,[random.randint(1,8) for _ in range(s)],random.choice(KINDS))
# large
for g in [2,3,4,5,7,10,25,100,316,1000,10000,49999]:
    for sty in STY:
        for km in KINDS:
            if random.random()<0.45: continue
            target=random.choice([1000,10000,100000])
            s=max(1,int((target/g)**random.choice([0.5,0.8,1.0])/random.choice([1,3,10])))
            h=degs(s,sty)
            while len(h)>1 and 1+len(h)+g*sum(h)>100000: h=h[:len(h)//2] if sty not in('skew',) else [1]*(len(h)//2-1)+[h[-1]//2 or 1]
            if 1+len(h)+g*sum(h)>100000: h=[max(1,99998//g)]
            run(g,h,km)
for g,s in [(2,49999//1),(2,1),(3,1),(2,100)]:
    h=[1]*((99999)//3) if s>1000 else [99998//g//s]*s
    for km in ['path','mix']: run(g,h,km)
print('trees',cnt,'nmax',nmax,'D range',DL,DH,'violations',len(bad),bad[:5])
print('g: (max rank error, max |e(t)|)',dict(sorted(worst.items())))
print('max |e|-g over all',max(v[1]-g for g,v in worst.items()))
# controls: same verifier, altered construction
for mode in ['text','forward','alternate']:
    for g,h in [(2,[1]*1000+[1000]),(2,[100]*300),(5,[1]*500+[50]*200)]:
        n,lab,edges,_=build(g,h,adversary('path'),mode)
        print('control',mode,'g',g,'n',n,'max|e|',verify(n,lab,edges)[1],'allowed',g+8)
