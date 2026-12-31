# Fresh reader on "Trees with two big stars are graceful" (31 Dec 2026)

Page read: [`two_stars_B_31dec.md`](two_stars_B_31dec.md), from the page alone. The first version, referee A's report and the check programs were not opened.

## Verdict: **stands**

I found no gap. The argument proves the theorem and the corollary as stated. There are four small wording repairs (below); none changes a statement, a constant or an exponent. No status is set here.

## The places I was asked to attack

**6.1(b), two given elements both used.** Holds. I went through all pairs of items (number of s; edge p–c; edge s–g) in both drawing orders.
* If the two elements fix the values of two different nodes, the earlier one has O(1) possible values whatever came before, and so has the later one. This includes c = e with p = e±ℓ, where the condition falls on the *earlier* draw p, and an edge to S at c together with the edge p–c (p has at most 4 values).
* The only case in which one choice does both is a node touching S: its number and its length to S, or two lengths to S. That is the τP/n term. It costs P/n per piece, and there are at most 3n^(1−γ) pieces.

**6.2, second touching node.** Holds.
* W is symmetric and π* is its stationary law, so one step replaces the error f by an average of f, and depth costs nothing.
* For r touching g′ below a parent with law fπ*, the factor F_x/F_x(g′) is 1±O(e). The sum over x then gives F_y, or F_y(g) if the parent is p. The law of r is π(y)ι(|y−g′|)(1±O(e)).
* A child of r sums to F_y(g′), which is again 2h(y)(1±O(e)). If p touches both g and g′, R(g,g′) and F_y(g,g′) are the tests needed. All of them are in the core list.
* Along one path the correction occurs at most twice, so the constant is absolute. Nodes in side branches do not matter, because the draw is sequential and normalised.

**6.4, core and follower tests.** The split is sound, and there is no circle.
* The laws in 6.2–6.3 for ordinary pieces use R, F, H with non-special g only. These contain only factors ι, and their drift is bounded by the core error alone.
* Followers enter only through "normaliser ≥ 1/8" (special pieces), through (★), and through §7. For special pieces nothing but the crude kP/n is used.
* Factor V: the first-order terms cancel exactly, since κh/(n′A) + (1−θ)·(ρ−κ)h/(n′A(1−θ)) = ρh/(n′A).
* The factor in (G) really is Φ_i ≤ 3 times at most 4 times an absolute constant, so the Gronwall loss β^(−K₁) = n^(12K₁c) is right.
* The excluded tests H at ℓ = g and M−g do have to be excluded (see the program below), and the crude bound for those four lengths is enough.

**Order of constants.** Sound. K₁ comes from normalisers, factor counts and ideal values and does not see c. K₂ counts fixed powers of 1/ε. c comes after both. With c = γ/(40(K₁+K₂+10)): (12K₁+K₂)c ≤ 0.3γ < γ/3, K₂c ≤ γ/40, 25c ≤ γ/16 < γ/8. β^(−K₁) is rightly kept out of P.

**Concentration bounds.**

| where | what I checked | result |
|---|---|---|
| Placing S (McDiarmid) | mean ≥ ε⁶n/10, one pair moves N by O(1), union over (2n)⁵ | holds; S is placed adaptively, and N is controlled for all g₁..g₅ beforehand |
| Lemma 4 (McDiarmid) | one pair moves a test by O(P/n); exponent 2n^(1/5)/P²; O(n⁵) tests fixed before the draw | holds; the parity switch and S are bounded in the worst case |
| 6.5 (Azuma) | order and sizes of pieces fixed in advance; stopping known at time j; steps ≤ 2kP/n also under conditioning on G; exponent n^(1/10+γ)/(8P²) | holds |
| cherry counts, §7 (McDiarmid) | concerns Z only, so it survives the placing | holds |

Conditioning on G: the change in a mean is at most 2P(not G)/P(G) times the largest change, so k³P/n² per piece and L²P/n = Pn^(−2γ) in all. Correct.

## The rest, checked by hand

* §1: every line of the repair table, both kinds of half pair, (★), Lemma 1, each comparison in Lemma 2 (including that y₃, y₄ give six exceptional b at most), and the matching by Hall's theorem.
* §2: both counts in Lemma 3 with the ends, b ≤ 1, and Σh = Σb.
* §3: the case table for u, v, x, x′, M and {2, M−2}; all lengths ≥ M used once; the probabilities of being available; at most two edges from a piece to S; at most 3n^(1−γ) pieces.
* §5: the coincidences in R, F, H; the Claim, including g = 0 and g′ = M together (both lengths and the number in one fold pair).
* 6.5–6.6: δ, Gronwall with s decreasing (left endpoints, so the sum is below the integral), and all three cases of (★).
* §7: |Y₀| from R, the count of long left-overs from D_z, the ranges of a, b, y₁, the lower bound ε^10·z/2000. When a repair is carried out, all earlier ones have smaller z, also with even repairs standing between the two halves of an odd pair.
* The corollary.

## Small repairs (wording only)

1. Lemma 4, parity tests for F: for x < z₀ the allowed y number at least w − z₀ − O(1), not w − O(1). The bound 1/2 − O(η) used next is already the right one.
2. §5: say that in every test the terms in which two of the *lengths* agree are left out, as in the draw. Lemma 4 uses this ("every allowed term"); it is at most O(1) terms.
3. 6.1(b), last case (edge to S at c and the edge p–c): p has up to 4 values, not two. This is absorbed by P.
4. "At most P" is used several times in a row (for example, P(not G) times kP/n is written k³P/n²). Say once that K₂ is chosen for the final products, so that P·P may be written P. The list is finite, so nothing is circular.

## By program (my own, a control and not a part of the proof)

| test | expected | seen |
|---|---|---|
| **Finish:** M = 6000, random Z, 8 repairs of mixed parity, 100 other cherries; 60 random states | every free number and every free length used exactly once, whenever repairs are found | 43 of 60 completed, and all 43 are exact. In the other 17 some repair found no candidate; the page promises candidates only for large n |
| **Laws of 6.2:** exact, p touches g, r touches g′, then child, grandchild; M = 800, 2000, 5000 | error falls about like M^(−1/2) and does not grow with depth | root mean square error for the grandchild 0.074–0.099, 0.046, 0.026–0.033; no growth from r to grandchild |
| **Law of a length, 6.3,** same runs | b(ℓ)ι(ℓ)/n′, except at g′ and M−g′ below r | error 0.12–0.13, 0.06–0.07, 0.04–0.05; at ℓ = g′, M−g′ it is off by 12–40% and does not improve with M: the exclusion is needed |
| **Whole placing of §4,** R, F, H with 0, 1, 2 further lengths; M = 32000, left-over share about 0.3 | drift is governed by the share of exceptional edges, about 1/(piece size) | final root mean square error 0.28 (pieces of 6), 0.065 (20), 0.075 and 0.109 (60, two runs: random noise dominates) |

In the last test I first used pieces of 6 nodes at every size and the error hardly fell with M (0.31–0.33, 0.27–0.29, 0.23–0.27 for M = 4000, 16000, 64000). That is what 6.4 predicts for pieces of bounded size. On the page this share is 3n^(−γ).

The scripts are in the appendix.

## What I could not check

* No run is at a size where the theorem's own constants apply (c is at most γ/400, so n₀ is astronomically large). The programs test identities, laws and trends, not the theorem.
* The repair, parity, special and D tests were checked by hand only; the placing program follows R, F and H.
* The simulated pieces are random small trees with one or two edges to random numbers g, not pieces cut from one tree.
* McDiarmid's and Azuma's inequalities are taken as standard. The credits in §0 were not compared with the cited papers.

## Appendix: the three scripts

<details><summary>finish.py</summary>

```python
# Lemma 1/2: synthetic state, run the finish of sec.1/7, check every free number and length used exactly once
import random,sys
def run(M,seed):
    R=random.Random(seed); H=M//2
    pairs=list(range(1,H)); R.shuffle(pairs)
    Z=set()
    for y in pairs[:int(.5*len(pairs))]: Z|={y,M-y}
    non=[e for y in pairs[int(.5*len(pairs)):] for e in (y,M-y)]
    r=8
    while 1:
        Y0=R.sample(non,r); D0=R.sample([e for e in non if e<M-M//50],r)
        if (sum(Y0)+sum(D0))%2==0 and all(y+d!=M for y,d in zip(Y0,D0)): break
    rest=[x for x in non if x not in Y0]
    ch=set(R.sample(rest,int(.3*M)))   # cherries on used numbers
    free=set(ch); usedp=set(); N=[];Le=[]; typ=[]
    fp=lambda y:min(y,M-y)
    def leaf(a,y): N.append(y);Le.append(abs(a-y))
    J=sorted(zip(D0,Y0),reverse=True)
    pend=None
    for idx,(d,y0) in enumerate(J):
        odd=(d+y0)%2
        ts=[t for t in range(2-d%2,min(M-d,M//8),2)]; R.shuffle(ts)
        for t in ts:
            a=(M-d+t)//2;y1=(M+d+t)//2;b=y0+t if y0<=H else y0-t
            if a==b or a not in free or b not in free: continue
            need=[t,y1]
            if not odd: need.append(b//2)
            elif pend is not None:
                bb=pend; need+= [(b+bb)//2,abs(b-bb)//2]
            if any(e not in Z or fp(e) in usedp for e in need) or len({fp(e) for e in need})<len(need): continue
            break
        else: return None
        free-={a,b}; usedp|={fp(e) for e in need}
        leaf(a,y1);leaf(a,t);leaf(b,y0); typ+=[('v',y1),('u',t)]
        if not odd: leaf(b,b//2);typ.append(('u',b//2))
        elif pend is None: pend=b
        else:
            lo,hi=min(b,pend),max(b,pend);y3=(lo+hi)//2;y4=(hi-lo)//2
            leaf(lo,y3);leaf(hi,y4);typ+=[('u',y3),('u',y4)];pend=None
    assert pend is None
    oth=R.sample(sorted(free),M//60)
    for a in oth:
        while 1:
            if a>=H: y=R.randrange(1,a);z=a-y;k='u'
            else: y=R.randrange(a+1,M);z=M+a-y;k='v'
            if y in Z and z in Z and y!=z and fp(y) not in usedp and fp(z) not in usedp and fp(y)!=fp(z):break
        usedp|={fp(y),fp(z)};leaf(a,y);leaf(a,z);typ+=[(k,y),(k,z)]
    assert sum(k=='u' for k,_ in typ)%2==0
    for k,y in typ: leaf(0 if k=='u' else M,M-y)
    for y in Z:
        if y<H and y not in usedp:
            c=R.choice([0,M]);leaf(c,y);leaf(c,M-y)
    assert sorted(N)==sorted(Z|set(Y0)) and sorted(Le)==sorted(Z|set(D0)); return True
c=[run(6000,s) for s in range(60)]
print('finish ok',c.count(True),'no candidate',c.count(None))
```

</details>

<details><summary>laws.py</summary>

```python
# exact laws of 6.2,6.3 at the start: p touches g -> r touches g2 -> child -> grandchild
import numpy as np
def go(M,seed,xi=.7):
    g=np.random.default_rng(seed);w=int(.2*M);z0=int(.01*w);I=np.arange(M+1);D=abs(I[:,None]-I);T=I[:,None]+I
    k=((abs(T-M)<w)&(D>0)&(M-D>z0))/w;k[[0,M]]=0;k[:,[0,M]]=0;h=.5*k.sum(1);n1=h.sum()
    b=np.bincount(D.ravel(),k.ravel())/2
    c=1-b[M-I];an=np.zeros(M+1,bool);al=an.copy();a=np.ones(M+1)
    for y in range(1,M//2):
        a[y]=a[M-y]=xi*(1-c[y]/2);r=g.random()
        if r<1-xi:continue
        r-=1-xi;an[[y,M-y]]=1;al[[y,M-y]]=1
        if r<xi*c[y]/2:an[M-y]=0;al[M-y]=0
        elif r<xi*c[y]:an[y]=0;al[M-y]=0
    n=np.where(an,1/a,0);le=np.where(al&(b>0),1/np.where(b>0,xi*b,1),0)
    G1,G2=int(.37*M)+1,int(.61*M);an_=an.copy();n[[G1,G2]]=0
    pi=h*n/n1;K=k*n[None]*le[D]
    d1=le[abs(I-G1)];d2=le[abs(I-G2)];ok=n>0
    p=pi*d1;p/=p.sum()
    def st(q,d=None):
        Q=K if d is None else K*d[None]; N=Q.sum(1);N=np.where(N>0,N,1);return (q/N)[:,None]*Q
    def rms(q,ref):
        m=ref>0;return np.sqrt(np.mean((q[m]/ref[m]-1)**2)),abs(q[m]/ref[m]-1).max()
    J=st(p,d2);r=J.sum(0);J2=st(r);ch=J2.sum(0);J3=st(ch);gc=J3.sum(0)
    print(M,'r: rms %.3f max %.3f'%rms(r,pi*d2),'child %.3f %.3f'%rms(ch,pi),'grandchild %.3f %.3f'%rms(gc,pi))
    ref=b*le/n1
    for nm,j,gg in(('edge below r',J2,G2),('next edge',J3,None)):
        L=np.bincount(D.ravel(),j.ravel()); keep=ref>0
        ex=[(l,round(L[l]/ref[l],2)) for l in((gg,M-gg) if gg else ()) if ref[l]>0]
        big=(b>.3)&keep; print('   length law',nm,'rms %.3f'%np.sqrt(np.mean((L[big]/ref[big]-1)**2)),'at g,M-g:',ex)
for M in(800,2000,5000):
  for s in(1,2): go(M,s)
```

</details>

<details><summary>proc.py</summary>

```python
# full placing process of sec.3-4 on a random tree split in pieces; core/follower tests followed; laws of 6.2/6.3 computed exactly
import numpy as np,sys
def go(M,seed,beta=.3,mf=.5):
    g=np.random.default_rng(seed);w=int(.15*M);z0=max(2,int(.002*w)); X=np.arange(M+1)
    b=np.zeros(M+1)
    for l in range(1,M):
        if M-l>z0:
            top=min(M-l-2,w-1)
            if top>=0:
                par=(M-l)%2; b[l]=(2*((top-par)//2+1)-(par==0) if top>=par else 0)/w
    def kv(x):
        k=np.zeros(M+1);lo=max(1,M-x-w+1);hi=min(M-1,M-x+w-1);y=np.arange(lo,hi+1);ok=(y!=x)&(M-abs(x-y)>z0);k[y[ok]]=1/w;return k
    h=np.zeros(M+1)
    for x in range(1,M): h[x]=.5*kv(x).sum()
    n1=h.sum(); assert abs(n1-b.sum())<1e-6
    m=int(mf*M); xi=(m+beta*M)/n1; an=np.zeros(M+1,bool);al=an.copy()
    c=1-b[M-X]; a=np.zeros(M+1)
    for y in range(1,M//2):
        a[y]=a[M-y]=xi*(1-c[y]/2);r=g.random()
        if r<1-xi: continue
        r-=1-xi; an[y]=an[M-y]=al[y]=al[M-y]=1
        if r<xi*c[y]/2: an[M-y]=0;al[M-y]=0
        elif r<xi*c[y]: an[y]=0;al[M-y]=0
    S=[]
    G=[int(q) for q in g.choice(np.where(an[M//4:3*M//4])[0]+M//4,40,replace=False)]
    an[G]=0
    mi=0
    def iot():
        A=a-mi*h/n1;B=b*(xi-mi/n1)
        with np.errstate(all='ignore'): return np.where(an,1/A,0),np.where(al&(b>0),1/B,0)
    def test(g1,g2,x,l):
        n,le=iot();d1=le[abs(X-g1)];d2=le[abs(X-g2)];K=kv(x)*n*le[abs(X-x)]
        xs=np.arange(1,M-l);kk=(abs(2*xs+l-M)<w)*float(M-l>z0)/w/b[l]*n[xs]*n[xs+l]
        H=2*kk.sum();Hg=(kk*(d1[xs]+d1[xs+l])).sum();Hgg=(kk*((d1*d2)[xs]+(d1*d2)[xs+l])).sum()
        R=h*n/n1
        return np.array([R.sum(),(R*d1).sum(),(R*d1*d2).sum()]+[v/(2*h[x]) for v in (K.sum(),(K*d1).sum(),(K*d1*d2).sum())]+[H/2,Hg/2,Hgg/2])
    Ts=[(G[i],G[i+1],int(g.integers(1,M)),int(g.integers(5*z0,M-5*z0))) for i in range(0,16,2)]
    Ts=[t for t in Ts if t[3] not in(t[0],M-t[0],t[1],M-t[1])]
    out=[]; ks=int(sys.argv[3]); step=max(1,m//ks//5); it=0;rej=0
    while mi+ks<=m:
        if it%step==0: out.append((mi/m,np.sqrt(np.mean([(test(*t)-1)**2 for t in Ts]))))
        n,le=iot()
        g1,g2=g.choice(G,2,replace=False); r2=int(g.integers(0,ks)) if g.random()<.03 else -1
        while 1:
            pos=[];L=[];bad=False
            for i in range(ks):
                if i==0: p=h*n*le[abs(X-g1)]
                else:
                    par=pos[int(g.integers(max(0,i-4),i))]; p=kv(par)*n*le[abs(X-par)]
                if i==r2: p=p*le[abs(X-g2)]
                cs=np.cumsum(p); 
                if cs[-1]<=0: bad=1;break
                y=int(np.searchsorted(cs,g.random()*cs[-1],side='right'));pos.append(y)
                L.append(abs(y-(g1 if i==0 else par)))
                if i==r2:L.append(abs(y-g2))
            if not bad and len(set(pos))==len(pos) and len(set(L))==len(L):break
            rej+=1
            if rej>200000: print("stuck",mi);return
        an[pos]=0;al[L]=0;mi+=ks;it+=1
    out.append((mi/m,np.sqrt(np.mean([(test(*t)-1)**2 for t in Ts]))))
    n,_=iot(); print(M,'pieces',it,'size',ks,'rejected',rej,'left numbers',an.sum(),'left lengths',al.sum(),'pred',round(n1*(xi-mi/n1)))
    print('  rms(test-1):',' '.join('%.2f:%.3f'%o for o in out),flush=True)
go(int(sys.argv[1]),int(sys.argv[2]))
```

</details>

Runs: `python3 finish.py`; `python3 laws.py`; `python3 proc.py M seed piece_size`.
