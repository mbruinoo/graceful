"""Referee UU: brute-force Lemma F2 (frame E), k = 7..401 odd (K = 3..200), own code."""
def runs(xs):
    xs=sorted(xs); out=[]; 
    for x in xs:
        if out and x==out[-1][-1]+1: out[-1].append(x)
        else: out.append([x])
    return out
bad=[]
for k in range(7,402,2):
    K=(k-1)//2; J=2*k; N=4*k
    # top: Family 4 hub set, T = H-J
    H=[k-1]+list(range(k+1,2*k-1))+list(range(2*k,3*k+1)); assert len(H)==J
    T=sorted(h-J for h in H)
    assert T==sorted([-(k+1)]+list(range(-(k-1),-1))+list(range(0,k+1)))
    Tp=[t for t in T if t not in (0,1)]; assert len(Tp)==J-2
    P=[3,4,5]; Q=4*k-5
    frame=[((6,8),-6),((7,k+5),k-3),((k+4,4*k-4),-(k-2))]
    used=set(P)|{Q}|{x for (a,b),t in frame for x in (a,b)}
    assert len(used)==10
    dom=sorted(set(range(1,N+1))-used)
    rs=runs(dom)
    # step 1
    exp=[[1,2],list(range(9,k+4)),list(range(k+6,4*k-5)),list(range(4*k-3,4*k+1))]
    assert rs==exp,(k,rs)
    assert all(r[0]%2==1 and len(r)%2==0 for r in rs)
    assert [len(r) for r in rs]==[2,k-5,3*k-11,4]
    nd=len(dom)//2; assert nd==2*k-5 and 1+(k-5)//2+(3*k-11)//2+2==2*k-5
    # step 2 minima
    mins=[dom[i] for i in range(0,len(dom),2)]+[3,Q,6,7,k+4]
    B0=sorted([1,3,6]+list(range(7,2*J,2)))
    assert sorted(mins)==B0
    assert all(dom[i+1]==dom[i]+1 for i in range(0,len(dom),2))
    # step 3
    fs=[t for _,t in frame]
    assert len(set(fs))==3 and all(t in Tp for t in fs)
    rest=sorted(set(Tp)-set(fs)); assert len(rest)==nd
    # step 4
    img=[3,4,5,Q+1]+[x+t for (a,b),t in frame for x in (a,b)]
    assert sorted(img)==sorted({0,2,3,4,5,6,k+4,2*k+2,3*k-2,4*k-4}) and len(set(img))==10
    M=set([0]+list(range(2,N+1))); assert set(img)<=M
    Mp=sorted(M-set(img))
    exp=[list(range(7,k+4)),list(range(k+5,2*k+2)),list(range(2*k+3,3*k-2)),list(range(3*k-1,4*k-4)),list(range(4*k-3,4*k+1))]
    assert runs(Mp)==exp
    assert [len(r) for r in exp]==[k-3,k-3,k-5,k-3,4]
    # index form
    ys=[r[j] for r in exp for j in range(0,len(r),2)]
    Vo=sorted(y//2 for y in ys if y%2==0); Ve=sorted((y-1)//2 for y in ys if y%2==1)
    U=sorted((dom[i]-1)//2 for i in range(0,len(dom),2))
    Do=sorted((t+1)//2 for t in rest if t%2); De=sorted(t//2 for t in rest if t%2==0)
    rep=lambda L:sorted(x for a,b in L for x in range(a,b+1))
    assert U==rep([(0,0),(4,K+1),(K+3,4*K-2),(4*K,4*K+1)]),(K,'U')
    assert Vo==rep([(K+3,2*K+1),(3*K+1,4*K-1)]),(K,'Vo')
    assert Ve==rep([(3,K+1),(2*K+2,3*K-1),(4*K,4*K+1)]),(K,'Ve')
    assert Do==[d for d in range(2-K,K+2) if d not in (0,1)],(K,'Do')
    assert De==[d for d in range(-K-1,K+1) if d not in (0,-3,K-1)],(K,'De')
    assert len(U)==len(Do)+len(De)==4*K-3
print("Lemma F2 brute force OK for k=7..401 odd (K=3..200)")
