"""SPREAD.md: the exact plan (arithmetic only, no tree is written out).  Lengths of all stretches given; finds strand numbers and the places of all exchange rows.
Upper pieces: fan arcs of 4i edges, each lengthened by the rows below the fan; the ends of stretches in special rows at random heights.
Final check: strands in every row add up to w with at least 10 per stretch; every length exact; rows at least 10K apart.
Expected before the run: all right once R >= 100 h and all stretches >= 25 R."""
import random,sys
def plan(lam,R,hs,w,K,G):
    """lam[-1] belongs to the stretch that ends in z2. hs = rows below the fan in the upper part. lam may be changed by 1 for parity"""
    m=len(lam);q=w//2
    up=[4*i+2*hs for i in range(1,q+1)];G.shuffle(up);cap=[4*i for i in range(1,q+1)];G.shuffle(cap)   # arcs and caps in the order in which they are given out
    ends=[(G.randrange(hs),G.randrange(hs)) for _ in lam];C=[];F=[];tot=0;L=0;ai=ci=0
    for i in range(m-1):
        L+=lam[i];c=2;tot+=sum(ends[i])+2*R+cap[ci];ci+=1
        while abs(L-tot)>abs(L-(tot+up[ai]+2*R+cap[ci])): tot+=up[ai]+2*R+cap[ci];ai+=1;ci+=1;c+=2
        if (L-tot)%2: lam[i]+=1;L+=1        # the sides of the ends decide the parity; here it is given
        C.append(c);F.append((L-tot)//2)
    c=w-sum(C);C.append(c)
    assert min(C)>=18,('strands',min(C))
    # exchange rows: S_i gives two strands to S_(i+1) at r, gets them back at r2; partial sum i changes by 2(r-r2)
    used=[];gap=10*K
    def free(x): return all(abs(x-u)>gap for u in used)
    rows=[]
    for i,e in enumerate(F):
        parts=[e] if abs(e)>=R/50 else [e+R//10,-(R//10)]
        for d in parts:
            for _ in range(2000):
                a=G.randrange(R//5,R*4//5-abs(d)) if R*4//5-abs(d)>R//5 else -1
                if a>=0 and free(a) and free(a+abs(d)): break
            else: raise RuntimeError('no place')
            used+=[a,a+abs(d)];r,r2=(a+abs(d),a) if d>0 else (a,a+abs(d));rows.append((i,r,r2))
    # ---- check
    ev=[]
    for i,r,r2 in rows: ev+=[(r,i,-2),(r2,i,2)]
    ev.sort();cur=C[:];ln=[0]*m;last=0;lo=min(cur);us=sorted(used)
    for x,i,d in ev:
        for j in range(m): ln[j]+=cur[j]*(x-last)
        last=x;cur[i]+=d;cur[i+1]-=d;lo=min(lo,min(cur));assert sum(cur)==w and min(cur)>=10
    for j in range(m): ln[j]+=cur[j]*(R-last)
    assert cur==C and all(b-a>gap for a,b in zip(us,us[1:]))
    ai=ci=0
    for j in range(m-1):
        n=C[j]//2;ln[j]+=sum(ends[j])+sum(up[ai:ai+n-1])+sum(cap[ci:ci+n]);ai+=n-1;ci+=n;assert ln[j]==lam[j],(j,ln[j],lam[j])
    return C,lo,len(used)
if __name__=='__main__':
    G=random.Random(1)
    for name,a in [('balanced binary, equal',a) for a in(3,4,5,6,7)]+[('balanced binary, 1 to 5',a) for a in(3,5,7)]:
        L=2**a;m=2*L-3;K0=None                      # leaves L, branch nodes L-2
        k=4
        wt=[1]*m if 'equal' in name else [G.uniform(1,5) for _ in range(m)]
        while 3**k<30*sum(wt)/min(wt): k+=1
        w=3**k;K=20*k*k+2;hs=(L+2*k+81)*K;h=w+hs;R=max(100*h,2000*m*K)
        tot=R*w;u=tot/sum(wt);lam=[int(x*u) for x in wt]
        C,lo,n=plan(lam,R,hs,w,K,G);N=sum(lam)
        print('%s: L=%d, %d stretches, w=%d, R=%.1e: strands %d to %d, never below %d; %d exchange rows; shortest stretch / (sqrt(n) ln n) = %.0f'%(name,L,m,w,R,min(C),max(C),lo,n,min(lam)/(N**.5*__import__('math').log(N))),flush=True)
