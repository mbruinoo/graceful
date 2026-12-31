"""SWITCHES.md: identities and small runs behind the finish with plain leaves.  Own code, standard library only."""
import random
random.seed(1)
# (1) the switch
cnt=0
for _ in range(200000):
    N=random.randrange(40,4000); a=random.randint(0,N);y=random.randint(0,N);z=random.randint(1,N//2);t=random.randint(1,N//8)
    if (a+y+z)%2: continue
    a1=(a+y-z)//2;y2=(a+y+z)//2;y1=a1-t;a2=y-t;g=(z-y+a)//2
    without=[(a1,y1),(a2,y2)]; with_=[(a,y1),(a2,y),(a1,y2)]
    L=lambda M:sorted(abs(p-q) for p,q in M)
    assert L(without)==sorted([t,abs(g+t)]) and L(with_)==sorted([t,abs(g+t),z]); cnt+=1
    if 3*N/8<=a<=5*N/8 and 3*N/8<=y<=5*N/8: assert all(0<=v<=N for v in(a1,y1,a2,y2)) and abs(g+t)<=N//2
print("switch: identity holds in",cnt,"random cases; inside the interval whenever a, y are in the middle quarter")
# (2) the balanced law: weight 1/(g(a) g(y) G(l)) gives every slot, number and length the same total
for N in (200,201,1000):
    H=N//2; g=[sum(1 for y in (max(0,x-H),) ) and (min(N,x+H)-max(0,x-H)) for x in range(N+1)]   # numbers y != x with |x-y|<=H
    G=[0]+[2*(N+1-l) for l in range(1,H+1)]
    for x in range(N+1): assert g[x]==sum(1 for y in range(N+1) if 1<=abs(x-y)<=H)
    da=[sum(g[y]*G[abs(x-y)]/(g[x]*g[y]*G[abs(x-y)]) for y in range(N+1) if 1<=abs(x-y)<=H) for x in range(N+1)]
    dl=[sum(g[x]*g[x+l]/(g[x]*g[x+l]*G[l]) for x in range(N+1-l))*2 for l in range(1,H+1)]
    assert all(abs(d-1)<1e-9 for d in da+dl) and sum(g)==sum(G)
    print("law, N =",N,": all totals equal; density of slots between %.2f and %.2f, of lengths between %.2f and %.2f"%(min(g)/N,max(g)/N,min(G[1:])/N,max(G)/N))
# (3) a whole gadget in random sets of density .8: one slot a, one number y, a list of K even lengths; for EACH length of the list it
# can be completed with that length and no other.  (The 2K conditions on a1, y2 depend on a+y only, so N must be large against density^(-2K).)
def gadget(N,K,den=.8):
    H=N//2; A={x for x in range(N+1) if random.random()<den};Y={x for x in range(N+1) if random.random()<den};D={l for l in range(1,H+1) if random.random()<den}
    Z=random.sample(range(2,H+1,2),K); D-=set(Z)
    for tries in range(1,2000001):
        a=random.randint(3*N//8,5*N//8);y=random.randint(3*N//8,5*N//8)
        if (a+y)%2 or a not in A or y not in Y: continue
        A1=[(a+y-z)//2 for z in Z];Y2=[(a+y+z)//2 for z in Z]
        if any(v not in A or v==a for v in A1) or any(v not in Y or v==y for v in Y2): continue
        uA={a,*A1};uY={y,*Y2};uD=set();sw=[]
        for z,a1,y2 in zip(Z,A1,Y2):
            g=(z-y+a)//2
            for t in range(1,N//8):
                y1,a2,l=a1-t,y-t,abs(g+t)
                if y1 in Y and a2 in A and t in D and l in D and l!=t and y1 not in uY and a2 not in uA and t not in uD and l not in uD: break
            else: return None
            uA.add(a2);uY.add(y1);uD|={t,l};sw.append((a1,y1,a2,y2))
        for i in range(K):
            M=[]
            for j,(a1,y1,a2,y2) in enumerate(sw): M+=[(a,y1),(a2,y),(a1,y2)] if j==i else [(a1,y1),(a2,y2)]
            assert sorted(p for p,q in M)==sorted(uA) and sorted(q for p,q in M)==sorted(uY) and sorted(abs(p-q) for p,q in M)==sorted(uD|{Z[i]})
        return tries
    return None
for K in (2,5,10): print("gadget with a list of",K,"lengths, N = 20000, density .8; pairs (a,y) tried until built (all",K,"completions right):",[gadget(20000,K) for _ in range(4)])
# (4) the switch also with t < 0 (length |t|); the ranges used in Lemma 6
bad=0
for _ in range(300000):
    N=8*random.randrange(10,500);M=lambda:random.randint(3*N//8,5*N//8);S=lambda:random.randint(1,N//8)
    kind=random.randrange(3)
    if kind==0:a,y,z,sg=M(),M(),random.randint(1,N//2),random.choice((1,-1))
    elif kind==1:a,y,z,sg=random.randint(0,N),M(),S(),random.choice((1,-1))
    else:
        a,y,z=M(),random.randint(0,N),S();sg=1 if y>=N/2 else -1
    if (a+y+z)%2: continue
    t=sg*random.randint(1,N//8);a1=(a+y-z)//2;y2=(a+y+z)//2;y1=a1-t;a2=y-t;g=(z-y+a)//2
    assert sorted(abs(p-q) for p,q in[(a1,y1),(a2,y2)])==sorted([abs(t),abs(g+t)]) and sorted(abs(p-q) for p,q in[(a,y1),(a2,y),(a1,y2)])==sorted([abs(t),abs(g+t),z])
    bad+=not(all(0<=v<=N for v in(a1,a2,y1,y2)) and abs(g+t)<=N//2)
print("ranges for a list of lengths, slots, numbers, t of either sign: violations",bad)
# (5) the gap (Lemma 2): Q(f)=sum over triples of w*(f_a+f_y+f_l)^2 vanishes only on constants with sum 0
import numpy as np
for N,den in ((200,1),(200,.7),(400,.7),(800,.7),(400,.4)):
    H=N//2;pA=[x for x in range(N+1) if random.random()<den];pY=[x for x in range(N+1) if random.random()<den];pD=[l for l in range(1,H+1) if random.random()<den]
    ia={v:i for i,v in enumerate(pA)};iy={v:len(pA)+i for i,v in enumerate(pY)};il={v:len(pA)+len(pY)+i for i,v in enumerate(pD)}
    n=len(ia)+len(iy)+len(il);L=np.zeros((n,n));gg=lambda x:min(N,x+H)-max(0,x-H)
    for a in pA:
        for y in pY:
            l=abs(a-y)
            if l in il:
                w=(N+1)/(gg(a)*gg(y)*2*(N+1-l))*(N+1)
                I=[ia[a],iy[y],il[l]]
                for p in I:
                    for q in I: L[p,q]+=w
    d=1/np.sqrt(np.diag(L));e=np.linalg.eigvalsh(L*d[:,None]*d)
    print("gap, N =",N,"density",den,": smallest eigenvalues",*("%.4f"%v for v in e[:4]))
