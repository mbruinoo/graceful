"""Referee A, supplies: the whole exchange on one real tree, by sampling the actual numbers at the nodes.
Mixed degrees at once. Histogram of the lengths of ALL edges that the exchange or the windows touch, and of all numbers."""
import sys,numpy as np
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 3)
ty=sys.argv[1]; S=int(sys.argv[3]) if len(sys.argv)>3 else 20000
from moves import recipe
# tree: spine; exchange nodes of many degrees on it, far apart; leaf windows (parent of degree 4); leaves of the list
par=[-1]; site=[ty!='I']; role=['-']; last=0
def add(p,r='-',s=False): par.append(p); site.append(s); role.append(r); return len(par)-1
degs=[2,2,3,3,4,5,7,9,10,12,20,45,110,300] if ty=='II' else [3,3,3,4,5,8,13,40,100,300]
if ty=='III': degs=[1,2]+degs
hub=0
for d in degs:
    if ty=='III':                       # x hangs at the site (contact), its d mobile neighbours below
        x=add(hub,'x'); k=d
        kids=[add(x) for _ in range(k)]; end=kids[0]
    else:
        a=add(last if last or ty=='I' else hub); x=add(a,'x'); kids=[add(x) for _ in range(d-1)]; end=kids[0] if kids else a
    last=end
    for c in kids[1:]: add(c)           # so the neighbours of x are no leaves
    b=add(last); last=add(b)
    if ty!='II':
        for _ in range(40): add(last,'l')
    last=add(last)
if ty=='II':
    for _ in range(600): add(hub,'l')
W=2
for _ in range(W):
    b=add(last); p=add(b,'w'); add(p,'w'); add(add(p)); last=add(add(p))
n=len(par); par=np.array(par); site=np.array(site)
adj=[[] for _ in range(n)]
for v in range(1,n): adj[v].append(par[v]); adj[par[v]].append(v)
md=[sum(not site[w] for w in adj[v]) for v in range(n)]
X=[v for v in range(n) if role[v]=='x']; L=[v for v in range(n) if role[v]=='l']
wedge=[v for v in range(1,n) if not site[v] and not site[par[v]] and 'w' in (role[v],role[par[v]])]; s0=len(wedge)
w=sum(md[x] for x in X)
# equal mass mu at every x; leaves share each role evenly
rec={x:recipe(ty,md[x]) for x in X}
def kap(d): return {'I':d*d+d-8,'III':2*d,'II':d*d-5*d+18 if d<=9 else 2*d*d+12*d}[ty]
mass={x:sum(m*((a=='x')+(b=='x')) for _,m,a,b in rec[x]) for x in X}
mu=s0/sum(kap(md[x])/mass[x] for x in X)
duty={v:{} for v in range(n)}
for x in X:
    for mv,m,a,b in rec[x]:
        for r,who in (('1',a),('2',b)):
            q=m*mu/mass[x]
            if who=='x': duty[x][mv+r]=duty[x].get(mv+r,0)+q
            else:
                for l in L: duty[l][mv+r]=duty[l].get(mv+r,0)+q/len(L)
def leave(r,u):   # (density leaving u per unit mass, new number)
    if r[0]=='u': d,v=leave('U'+r[1],1-u); return d,1-v
    if r=='U1': return 2*(1-u),u/2
    if r=='U2': return np.where(u<.5,4*(1-2*u),0),2*u
    if r=='V1': return np.where(u<.75,(4/3)*2*(1-4*u/3),0),u/3
    return np.where(u<.25,8*(1-4*u),0),3*u
grid=np.linspace(0,1,2001); cap=max(sum(q*leave(r,grid)[0] for r,q in duty[v].items()).max() for v in X+L)
print(ty,'nodes',n,'degrees',[md[x] for x in X],'s0',s0,'mu %.4f (bound 12 s0/w = %.4f)'%(mu,12*s0/w),'largest density leaving a number %.3f'%cap); assert cap<1
B=20; hw=np.zeros(B); hx=np.zeros(B); hl=np.zeros(B); hn=np.zeros(B); hr=np.zeros(B)
comp=np.empty(n,int); sgn=np.zeros(n,bool); comp[0]=0; k=1
for v in range(1,n):
    p=par[v]
    if site[v]: comp[v]=0
    elif site[p] or 'w' in (role[v],role[p]): comp[v]=k; k+=1
    else: comp[v]=comp[p]; sgn[v]=not sgn[p]
ex=[(v,par[v]) for v in range(1,n)]; xs=set(X); ls=set(L)
cl=np.array([0 if v in set(wedge) else 1 if (v in xs or p in xs) else 2 if (v in ls) else 3 for v,p in ex]); E=np.array(ex)
# window edges: sampled. Edges at x and at the leaves: no edge has both ends changed, so its law is a weighted sum
# over the moves of its one changed end; its other end keeps the number the tree gives it (1-u in the same piece, 0 at a site).
bat=500
for _ in range(S//bat):
    z=rng.random((bat,k)); num=z[:,comp]; num=np.where(sgn,1-num,num)
    ln=np.abs(num[:,E[cl==0][:,0]]-num[:,E[cl==0][:,1]]); hw+=np.histogram(ln,B,(0,1))[0]
SS=S//bat*bat; M=200000; u=(np.arange(M)+.5)/M; H=lambda a,wt=None:np.histogram(a,B,(0,1),weights=wt)[0]*SS/M
for v in X+L:
    assert not any(t in xs or t in ls or role[t]=='w' for t in adj[v])
    stay=np.ones(M); outs=[]
    for r,q in duty[v].items():
        d,t=leave(r,u); outs.append((q*d,t)); stay-=q*d
    outs.append((stay,u)); assert stay.min()>0
    for wt,t in outs: hn+=H(t,wt)
    for y in adj[v]:
        if site[y]: o=0*u
        else: assert comp[y]==comp[v] and sgn[y]!=sgn[v]; o=1-u
        for wt,t in outs:
            if v in xs: hx+=H(np.abs(t-o),wt)
            else: hl+=H(np.abs(t-o),wt)
SS=S//bat*bat; f=lambda h,c:(h-h.sum()/B)*B/SS
np.set_printoptions(precision=2,suppress=True,linewidth=150)
print('excess of length density, in edges (20 cells)'); print('windows ',f(hw,0)); print('wanted  ',s0*(1-2*(np.arange(B)+.5)/B)); print('at x    ',f(hx,1)); print('leaves  ',f(hl,2)); tot=f(hw+hx+hl,0); print('sum     ',tot)
print('largest |sum| %.3f of %d; sampling error (window edges only) about %.3f; numbers at x and leaves: largest excess %.3f of %d nodes'%(np.abs(tot).max(),s0,np.sqrt(s0*B/SS),np.abs(f(hn,0)).max(),len(X+L)))
