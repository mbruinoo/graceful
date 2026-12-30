# Deciding read: "all but finitely many trees are A-cordial" (30 Dec 2026)

**Verdict: both proofs stand. No gap found, in any section.** For every abelian group A, all but finitely many trees are A-cordial; for A = Z_k and at least (2k + 2)K edges they are also k-gracious.
**Literature:** no earlier proof found of this, or of "k-cordial for fixed k and large trees", under the names tried; the search has holes, listed below.
**Nothing needs repair before the result is relied on.** Three remarks on wording are at the end.

Files read in full: [`short_B_30dec.md`](../../../notes/proofs/short_B_30dec.md), [`alltrees_B_30dec.md`](../../../notes/proofs/alltrees_B_30dec.md). The verdict was formed before opening the [referee report](alltrees_A.md) or running the authors' checks. The reader is an AI model, as were the writers and the earlier referees.

## `short_B_30dec.md`, section by section

| section | verdict | what was redone by hand |
|---|---|---|
| 1 Definitions, Corollary | right | σ(N\*) = σ(M\*) in both versions; N\* less one at 0 still has entries within 1 of each other, also when k divides n; reversing the colouring with m − x; the Corollary's removal of k leaves |
| 2 Erdős–Ginzburg–Ziv | right | for every finite abelian group, by the induction written there: after 2b − 2 sets, 2a − 1 elements are left. The cut into s blocks is right, the last block included |
| 2 Hall 1952 | right as used | Hall: b₁, …, b_k (repeats allowed) in an abelian group of order k are the differences of two orderings of the group exactly when they add to 0. Here b = z, and y and y − z are the two orderings |
| 2 Swap lemma | right | bad indices ≤ (β + β′)·D/(K − 1) < D; the two new values occur at most K − 2 times before, so at most K after, even if they are equal; z₀ itself is full, so it is not made again |
| 2 Tails | right | (T1) to (T3) are the standard forms; the terms stay within B of their means where used (B = 1 or 2) |
| 3 Free nodes | right | 6Λ nodes not good; n/6 good in one colour; at most 2 nodes at distance 2, so n/18. The triples are disjoint, both neighbours have degree 2 |
| 4 Frame | right | signs in both versions |
| 5 step 1, any c | **right for c far above k** | see below |
| 5 steps 2 to 5 | right | exponent 1.0975·L ≥ L; 4Δ + 6 ≤ 0.02656·W < W/36; (C) is a homomorphism being 0, so probability at least 1/k with no surjectivity needed; the rest adds to 0 |
| 6 merging, step 1 | right | T\* is a tree with m − 2q edges; no outer neighbour is in I; variance ≤ (n + q)/k ≤ 4W/3; exponent 1.12·L; W/(144g) ≥ 4·ln 64 > 16; (C) has probability exactly 1/k (coefficients −1, or −8 with −1 or −3) |
| 6 step 2 | right | the bounds on a, b, D |
| 6 step 3 | right, d_i = 2 included | see below |
| 6 step 4 | right, several cyclic factors | see below |
| 6 steps 5, 6 | right | class sums, 13 < n_{z,i}, 3.5Δ + 5.5 + 12g < 0.0275·W; class 0 gets a multiple of k with sum 0 because all other classes do |
| 7, 8 | consistent with the proof | the numerical conditions of section 8 |

**Section 5, step 1, with c much larger than k.** n_z = Σ_p c_p·[z_p = z], over different nodes p outside I, so the terms are independent. The mean is q/k; the squares have means adding to Σc_p²/k ≤ cq/k. With t = q/(2k), (T3) gives exp(−(q²/4k²)/(2cq/k)) = exp(−q/(8ck)). From n ≥ 144ck·ln(8k²) and q ≥ n/18 this is at most 1/(8k²). No relation between c and k is used, and c appears nowhere else in the proof.

**Section 6, step 3, the points where it could break.**
* *J.* Each a ≠ 0 has one parent, a − e_i with i its first coordinate that is not 0, and at most one child per factor: degree ≤ g + 1. An even number of odd counts is what a tree needs for J to exist, and Σb = 2D is even.
* *d_i = 2.* The full cycle is the two pairs {0, e_i} and {e_i, 0}, with tops 0 and e_i; the half cycle is {e_i, 0} twice, with top e_i. Both use both values twice. A pair is not determined by its two values, which is why the top is written on it; nothing later reads the top off the values.
* *Room.* A factor gets a parity cycle or a full/half cycle, never both. So (g + 1) + 2g + 4g = 7g + 1 ≤ 12g.

**Section 6, step 4.**
* (★) is an identity for every choice of J, cycles and moves, given (C). Its i-th coordinate modulo 2, for d_i even, contains only the term (n_i − t_i)e_i. So the parity is right for each even factor separately.
* For k even and d_i odd, (★) gives nothing, and the parity cycle (d_i pairs, an odd number) is needed and enough. Moves of one type change no other t_j with j ≥ 1.
* With all t_i ≡ n_i (mod k), 2(Z − Σz) = 0. The solutions are exactly the sums of (d_i/2)e_i over some of the even factors. The trade in factor i changes Z by (d_i/2)e_i and changes neither the values used, nor any t_j, nor the bound 5 on tops. The trades are independent, so every element of order at most 2 is reached.
* The order of choices is sound: r_i depends on t_i, which the trades do not change.

## `alltrees_B_30dec.md`, section by section

| section | verdict | what was redone by hand |
|---|---|---|
| Theorem, Corollary | right | K covers all three terms of (S); (2k + 2)K = 1.25·10⁷ and 5.5·10⁷ for k = 4 and 8; infinite A: the greedy numbering fits Definition 2.2 of [Erickson and others](https://arxiv.org/abs/2211.10044) |
| 0 (a), the 2025 preprint | right | see below |
| 1 Putting back k leaves | right | for node counts and edge counts, both versions |
| 2 Sums | right | 0 loses one edge, and 0 has the larger count |
| 2 Differences | right | room on the bottom leaves ≥ (k − 1)s − 1 ≥ n/2, that is 2k ≥ 5 + 1/k, true from k = 3 on (k = 3 itself: 2s ≥ n/2 from n ≥ 8); 0 is there N₀ ≥ i + 3 times |
| 3 Rounds | right | (S) with c = ⌊m_j/C⌋ ≥ 2k; more than m_j/(2C) edges go each round; J ≤ 1 + 2C·ln(m/K) |
| 3 Inner nodes | right | w was a leaf at v_j when removed, so an earlier removed neighbour u had w as its only neighbour, and w was the chosen node of that round. Within a round only v_j changes degree among the nodes that stay |
| 3 Last inequality | right | t − ln t ≥ k + 5k/K at t = 2k + 2, and the left side grows |
| 4, 5 | accurate | |

**The conflict with [Cichacz, Krupińska and Woźniak](https://arxiv.org/abs/2507.15083) is only apparent.** (Read: passages of their introduction and Theorem 2.6.) They restate the conjecture as "all but a finite number"; their Theorems 1.1 to 1.3 all assume that the tree has n = |A| nodes. For one group A that gives finitely many trees. The computation in section 0 (a) is right: with t·|A| nodes the element p + q must be missing once and present at least once, which is impossible only for t = 1.

## My own program

Written from the text only, before looking at the repository's checks; it is printed at the end.

| test | result |
|---|---|
| section 6, steps 2 to 4 (J, cycles, moves, trades) on random wanted counts satisfying (C), 21 groups, 60 cases each, among them Z₂⁴, Z₄×Z₄, Z₆×Z₄, Z₅×Z₂×Z₂; every b_l recounted | 1260 of 1260 right |
| control: the same without the trade | fails in every group of even order (only 3 of 60 right for Z₂⁴); the groups of odd order pass, as they should |
| Hall for every list with sum 0, all ten groups tried with up to 8 elements | right |
| Erdős–Ginzburg–Ziv, every list of 2k − 1 elements, groups with up to 6 elements | right |
| nine numerical conditions of `short_B` and two of `alltrees_B`, k = 2 to 2999 and powers of 2 up to 2³⁹⁹, g = 1 and the largest g | all hold |

The authors' [`check_short_B`](../../../notes/proofs/check_short_B/run.sh) and [`check_alltrees_B`](../../../notes/proofs/check_alltrees_B/run.sh), run afterwards: ALL PASSED, both. Not tested by me: steps 5 and 6 by program, and whole trees (by hand only; the authors' `whole.py` does both).

## Literature

| item | what it says | how read |
|---|---|---|
| [Erickson and others 2022](https://arxiv.org/abs/2211.10044) | Conjecture 6.3; a proof "seems far off at this time" | definitions, section 6, closing remarks |
| [Cichacz, Krupińska, Woźniak 2025](https://arxiv.org/abs/2507.15083) | as above | passages of the introduction, Theorem 2.6 |
| [Müyesser and Pokrovskiy 2025](https://arxiv.org/abs/2509.05280) | their methods "can confirm" Hovey's conjecture for k ≫ Δ; no details given. Labels many, degree bounded: not the case here | closing remarks |
| [Tuczyński, Wenus, Węsek 2019](https://arxiv.org/abs/1711.06294) | hypertrees for k = 2, 3; for other k open | passages |
| [Driscoll 2019](https://arxiv.org/abs/1909.12351) | k = 7, and a reduction of Hovey's conjecture to finitely many cases for each k, by lemmas credited to Hovey. It is conditional on those cases, so it does not give "all large trees" | passages |
| [Patrias and Pechenik 2020](https://arxiv.org/abs/2006.13764), [Cichacz 2021](https://arxiv.org/abs/2106.05685) | paths and other graphs for all groups | search results only |

Searched: arXiv's own search for "k-cordial", "A-cordial", "cordial trees" and "cordial Cichacz" (titles read, up to 50 each), and seven web searches with the names in the brief.
**Holes:** no list of citing papers (Semantic Scholar, the arXiv API and Cichacz's home page are blocked here). A 2024 talk, Cichacz, "On A-cordial trees", named in the [earlier report](alltrees_A.md), was not found and stays unread. Hall 1952 and Hovey 1991 were not opened; Hall's statement is from memory, and tested as above.

## Remarks (wording only)

1. `alltrees_B`, section 2, sums: the count "i − 1 inner edges, every other edge at a leaf and an inner node" needs i ≥ 1. The tree with 2 nodes has i = 0; it is A-cordial at once (numbers 0 and any other). The theorem never uses this case.
2. `short_B`, section 6, step 4: "a choice of r_i changes t_i by 2r_i" is relative to no moves.
3. `short_B`, opening: "read by nobody else" of section 6, steps 3 and 4, is no longer so; this report covers them.

## The program

```python
# own test of short_B section 6 steps 2-6 (written from the text only)
import random,itertools,sys
from collections import Counter,defaultdict
random.seed(7)
def run(ds,mode):
    g=len(ds);A=list(itertools.product(*[range(d) for d in ds]));k=len(A)
    add=lambda x,y:tuple((p+q)%d for p,q,d in zip(x,y,ds)); neg=lambda x:tuple(-p%d for p,d in zip(x,ds))
    sub=lambda x,y:add(x,neg(y)); O=(0,)*g
    mul=lambda c,x:tuple(c*p%d for p,d in zip(x,ds))
    def S(it):
        r=O
        for x in it:r=add(r,x)
        return r
    E=[O]+[tuple(int(j==i) for j in range(g)) for i in range(g)]
    sg=lambda c:S(mul(v,x) for x,v in c.items())
    while 1: # excess a,b, class sizes, required 2*Sz
        a={x:6*g+random.randrange(6) for x in A};D=sum(a.values())
        b={x:12*g for x in A};left=2*D-12*g*k
        for _ in range(left):b[random.choice(A)]+=1
        s=random.randrange(1,4); q=D+k*s
        n=[0]+[5*k+13*k+random.randrange(2*k) for _ in range(g)]
        n[0]=q-sum(n)
        if n[0]<0: s+=(-n[0])//k+1+30;q=D+k*s;n[0]=q-sum(n[1:])
        rhs=sub(mul(2,sg(a)),sg(b)); rhs=sub(rhs,S(mul(n[i],E[i]) for i in range(1,g+1)))
        sol=[x for x in A if mul(2,x)==rhs]
        if sol:break
    Sz=random.choice(sol)
    # odd counts
    pairs=[];rem=dict(b)
    par=lambda x:next(i for i in range(g) if x[i])+1
    for x in sorted(A,reverse=True): # child before parent (lex decreasing)
        if x!=O and rem[x]%2:
            i=par(x);pairs.append((i,x));rem[x]-=1;rem[sub(x,E[i])]-=1
    assert all(v%2==0 for v in rem.values())
    ti=lambda i:sum(1 for p in pairs if p[0]==i)
    def use(i,t):pairs.append((i,t));rem[t]-=1;rem[sub(t,E[i])]-=1
    ev=[]
    for i in range(1,g+1):
        d=ds[i-1]
        if d%2 and k%2==0 and (ti(i)-n[i])%2:
            for j in range(d):use(i,mul(j,E[i]))
        if d%2==0:
            for j in range(d):use(i,mul(j,E[i]))
            ev.append(i)
        c=[r for r in range(1,k+1) if (ti(i)+2*r-n[i])%k==0]
        assert c,"parity"
        for x in random.sample(A,random.choice(c)):
            use(i,add(x,E[i]));use(i,add(x,E[i]))
    assert min(rem.values())>=0
    for x in A:
        assert rem[x]%2==0
        pairs+= [(0,x)]*(rem[x]//2)
    assert len(pairs)==D
    Z=lambda:sub(sg(a),S(t for _,t in pairs))
    df=sub(Z(),Sz)
    for i in range(1,g+1):
        c=df[i-1]
        if c:
            assert i in ev and 2*c==ds[i-1]
            if mode=='noswap':continue
            for j in range(ds[i-1]):pairs.remove((i,mul(j,E[i])))
            for j in range(1,ds[i-1],2):pairs+=[(i,mul(j,E[i]))]*2
    chk=Counter()
    for i,t in pairs:chk[t]+=1;chk[sub(t,E[i])]+=1
    assert all(chk[x]==b[x] for x in A)
    ok=Z()==Sz and all((ti(i)-n[i])%k==0 for i in range(1,g+1))
    for i in range(1,g+1):
        c=Counter(t for j,t in pairs if j==i);assert max(c.values())<=5 and 2<=ti(i)<=5*k
    return ok
G=[(2,),(3,),(4,),(6,),(8,),(2,2),(2,3),(3,2),(4,2),(2,4),(2,2,2),(3,3),(2,6),(4,4),(2,2,3),(2,3,2),(2,2,2,2),(2,9),(5,2,2),(3,3,2),(6,4)]
for ds in G:
    r=[run(ds,'') for _ in range(60)];w=[run(ds,'noswap') for _ in range(60)]
    assert all(r);print(ds,'ok 60/60; without trade ok',sum(w),'/60')
# Hall and EGZ, exhaustive on small groups, no code from the repo
def hall(ds):
    A=list(itertools.product(*[range(d) for d in ds]));k=len(A);ix={x:i for i,x in enumerate(A)}
    sb=[[ix[tuple((p-q)%d for p,q,d in zip(x,y,ds))] for y in A] for x in A];n=0
    ad=[[ix[tuple((p+q)%d for p,q,d in zip(x,y,ds))] for y in A] for x in A];e=0
    z0=ix[(0,)*len(ds)]
    def rec(z,i,U,V):
        if i==k:return True
        for y in range(k):
            if not U>>y&1:
                v=sb[y][z[i]]
                if not V>>v&1 and rec(z,i+1,U|1<<y,V|1<<v):return True
        return False
    for z in itertools.combinations_with_replacement(range(k),k):
        t=z0
        for u in z:t=ad[t][u]
        if t==z0:n+=1;assert rec(z,0,0,0)
    if k<=6:
      for z in itertools.combinations_with_replacement(range(k),2*k-1):
        st=[set() for _ in range(k+1)];st[0]={z0}
        for u in z:
            for j in range(k-1,-1,-1):st[j+1]|={ad[t][u] for t in st[j]}
        e+=1;assert z0 in st[k]
    print('Hall',ds,n,'EGZ',e)
for d in [(2,),(3,),(4,),(2,2),(5,),(6,),(7,),(8,),(2,4),(2,2,2)]:hall(d)
# constants
from math import log,sqrt
bad=0
for k in list(range(2,3000))+[2**j for j in range(12,400)]:
    L=log(32*k*k)
    for g in {1,max(1,int(log(k,2)+1e-9))}:
        W=max(5e4*L,576*g*log(16*g*k*k));D5=sqrt(2.2*W*L);D=sqrt(3*W*L)
        c=[W/18>D5+1,4*D5+6<=W/36,W/18-D-1-6*g>0,W/(144*g)>13,3.5*D+5.5+12*g<.0374*W,3*W*L/(2*(4*W/3+2*D/3))>=L,2.2*W*L/(2*(W+D5/3))>=L,g*k*2.718281828**(-W/(576*g))*16*k<=1.0000001,.9*(W/24-g/k)>=.0374*W]
        C=144*k*log(8*k*k);K=max(k*W,2*k*C);t=2*k+2
        c+=[K/k*(t-log(t)) >= K+5, log(t)<=k+1]
        bad+=not all(c)
print('constants bad',bad)
```
