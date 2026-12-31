"""figures/almost_law.png: the law behind the front (ALMOST_ALL.md, Lemma 1), drawn from src/blurred/almost_law.json."""
import json,os,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__));d=json.load(open(os.path.join(H,'../blurred/almost_law.json')));Q=d['Q'];R=d['R'];T=d['T'];M=86
F=np.zeros((M,M));far={};psi={}
for e in d['sol']:
    if e[0]=='psi': psi[e[2]]=psi.get(e[2],0)+e[3]/Q
    elif isinstance(e[1],str): far[e[1],e[2]]=far.get((e[1],e[2]),0)+e[3]/Q
    elif e[2]<M and e[3]<M: F[e[3],e[2]]+=e[4]/Q/2
low=lambda i:i in(11,12,13,14,16,28,29) or i>=31
for i in range(M):
    for j in range(M):
        if i+j>=T and abs(i-j)<=R: F[j,i]=(far.get(('w0',i-j),0)+far.get(('w1',i-j),0))/2
        if i<11 and i!=4: F[j,i]=psi.get(i+j,0)
B=T+R+6
def tot(i,side):
    s=0
    for j in range(B):
        a,b=(i,j) if side=='L' else (j,i)
        if not low(a) and a>=11 or b<21: continue
        s+=3/11*psi.get(a+b,0) if a<11 else 0
    return s
def D(i,side):
    s=0
    for j in range(B):
        a,b=(i,j) if side=='L' else (j,i)
        if b<21: continue
        if a<11: s+=(psi.get(a+b,0) if side=='L' else 3/11*psi.get(a+b,0)); continue
        if not low(a) or abs(a-b)>R: continue
        s+=(near.get((a,b),0) if a+b<T else (far.get(('w0',a-b),0)+far.get(('w1',a-b),0))/2)
    return s
near={}
for e in d['sol']:
    if e[0]!='psi' and not isinstance(e[1],str): near[e[2],e[3]]=near.get((e[2],e[3]),0)+e[4]/Q/2
fig,ax=plt.subplots(1,2,figsize=(15,6.6),gridspec_kw=dict(width_ratios=[1,1.15]))
A=ax[0];im=A.imshow(np.where(F>0,F,np.nan),origin='lower',cmap='Blues',vmin=0,vmax=.05,extent=(0,M,0,M))
used=[4,15,30]+list(range(17,28))
for i in used: A.axvspan(i,i+1,color='#c0392b',alpha=.25,lw=0)
A.axhspan(0,21,color='#c0392b',alpha=.25,lw=0);A.plot([0,36],[36,0],color='k',lw=1.2)
A.set_xlabel('distance of the low number from the low end (units)');A.set_ylabel('distance of the high number from the high end (units)');A.set_title('How often a pair of numbers gets an edge (darker: more often)\nred: numbers used by the front; below the black line: lengths used by the front',fontsize=11)
A=ax[1]
for side,c,n in(('L','#1f6fb2','low end'),('H','#e08e0b','high end')):
    X=[i for i in range(M) if (side=='H' and i>=21) or (side=='L' and (low(i) or i<11 and i!=4))]
    A.plot([x+.5 for x in X],[1-2/3*(D(x,side)-1) for x in X],'o',ms=4.5,color=c,label=n)
A.axhline(1/3,color='#888',lw=1);A.text(M-1,.345,'average: one third',ha='right',color='#555');A.set_ylim(0,1);A.set_xlim(0,M);A.legend(frameon=False,loc='upper left')
A.set_xlabel('distance from the end (units)');A.set_title('Share of the free numbers that go to waiting leaves',fontsize=11)
for s in('top','right'): A.spines[s].set_visible(False)
plt.tight_layout();plt.savefig(os.path.join(H,'../../figures/almost_law.png'),dpi=95)
