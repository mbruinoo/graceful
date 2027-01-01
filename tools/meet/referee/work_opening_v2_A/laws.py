"""Is the error in Claim 14.2 a*/R or a*/H?  Contact laws after the trades of Folz 14.2, own code from the description.
A number z in 0..M has mass = integral of its density over a cell.  Mixtures: uniform minus w*(old rank)+w*(new rank).
Noise e_v-e_0, each uniform on 0..R.  Site number a: length z+noise-a.  Folded budget for a contact: same law with a=0, sign symmetric."""
import numpy as np
H=200000; x=np.arange(H+1)/H
def cells(cdf): return np.diff(cdf(x))
# t has density 2(1-x); cdfs of t, t/2, 3t/4, t/4 and mirror images
T=lambda c: (lambda y: 1-(1-np.clip(y/c,0,1))**2)
def law(c,mir): 
    p=cells(T(c)); return p[::-1] if mir else p
uni=np.full(H,1/H)
types={'U first  t->t/2':(1,.5,0),'U second t/2->t':(.5,1,0),'Ubar first':(1,.5,1),'Ubar second':(.5,1,1),
       'V first 3t/4->t/4':(.75,.25,0),'V second':(.25,.75,0),'V* mirrored':(.75,.25,1)}
w=.1   # share moved (times density), fixed before delta
print('type | largest step between neighbouring numbers inside 0..M, times H^2 (bounded = no jump) | ends, times H')
L={}
for k,(o,n,m) in types.items():
    p=uni-w*law(o,m)+w*law(n,m); assert p.min()>=0; L[k]=p
    print(f'{k:20s} {np.abs(np.diff(p)).max()*H*H:6.2f}   {p[0]*H:.3f} {p[-1]*H:.3f}')
def noisy(p,R,a):
    tri=np.convolve(np.ones(R+1),np.ones(R+1)); tri/=tri.sum()       # e_v-e_0 on -R..R
    n=1
    while n<H+4*R+10: n*=2
    full=np.fft.irfft(np.fft.rfft(p,n)*np.fft.rfft(tri,n),n)[:H+2*R]    # index i: value i-R
    get=lambda j: full[j+R]
    return get
print('\nmax over types and lengths of |law(a)-law(0)|*H : middle lengths a+R..M-a-R ; and excess over the budget at short lengths 1..3R')
print('   R      a    a/R     a/H | middle   excess/short')
for R in (200,2000):
  for a in (R//20,R//4,R):
    mid=sh=0
    for p in L.values():
        g=noisy(p,R,0); j=np.arange(a+2*R,H-a-3*R)
        mid=max(mid,np.abs(g(j+a)-g(j)).max()*H)
        j=np.arange(1,3*R); neg=np.where(j<=R,g(-np.minimum(j,R)),0)
        sh=max(sh,((g(j+a)-(g(j)+neg))*H).max())
    print(f'{R:5d} {a:6d} {a/R:6.2f} {a/H:7.4f} | {mid:.5f} {sh:.5f}')
# the page's shift lemma for arbitrary laws (jumps allowed): worst case is attained in order a/R
rng=np.random.default_rng(1); worst=0
for _ in range(300):
    N=int(rng.integers(50,400)); R=int(rng.integers(2,40)); a=int(rng.integers(0,R+1))
    z=rng.random(N)*(rng.random(N)<.5); z/=z.sum(); C=z.max()
    e0=int(rng.integers(0,R+1)); f=np.zeros(N+4*R+5)
    for e in range(R+1): f[e-e0+2*R:e-e0+2*R+N]+=z/(R+1)
    d=np.abs(f[a:]-f[:len(f)-a]).max() if a else 0
    b=2*a*C/(R+1); assert d<=b+1e-12; worst=max(worst,d/b if b else 0)
print('\nshift lemma, 300 random laws: holds; largest ratio to the bound',round(worst,3))
