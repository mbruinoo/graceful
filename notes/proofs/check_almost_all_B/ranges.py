"""usage: python3 ranges.py U N (U = 1, 3, 9, ...; N >= 992U).  Reader B, own check for almost_all_B_31dec.md, section 6: the parameter ranges of (S2'), (S3'), (S4') with the real front.
For every element near an end, every extreme length, and random ones: EVERY parameter value in the stated ranges must give free elements of the
stated parity and edges with J > 0 by (L4) (a),(b),(c); only the linear coincidences listed in the text may fail.  Prints the least share."""
import random,itertools
rnd=random.Random(5)
A_=[4,15]+list(range(17,28))+[30]
def setup(U,N):
    lo={0,*range(6,12)};hi=set(range(6));q=1
    while q<=U:
        for r in range(q):
            lo|={t*q+r for t in A_};hi|={t*q+r for t in range(7,21)}
        q*=3
    free=[True]*(N+1)
    for x in lo:free[x]=False
    for y in hi:free[N-y]=False
    fl=lambda l:1<=l<=N and (N-l>=39*U or (N-l>=36*U and (N-l-36*U)%2==0))
    return free,fl
def run(U,N):
    free,fl=setup(U,N)
    fn=lambda x:0<=x<=N and free[x]
    cell=lambda x,e:(x if e==0 else N-x)//U
    def J(x,y):                                  # J(x->y) at least kappa/n, by (L4)
        if x==y or not fn(x) or not fn(y):return False
        l=abs(x-y)
        if 2*l<=N:return True
        a,b=min(x,y),N-max(x,y)
        if not fl(l):return False
        if a<11*U:return 50*U<=a+b<81*U
        return b>=21*U and abs(a//U-b//U)<=35
    def mid(x):return (3*N/8,N/2) if 2*x<=N else (N/2,5*N/8)
    def pick(r,par,k=60):                        # k values of given parity spread over the open range r
        a,b=r;v=[int(a)+1+int((b-a-2)*i/(k-1)) for i in range(k)];v=[x+((x-par)%2) for x in v];return [x for x in v if a<x<b]
    def I(z):                                    # low ends for a long length of place z : an interval of 4U numbers
        Z=z/U
        a=11*U if Z<56 else 31*U if Z<62 else (z+1)//2
        return (a-1,a+4*U)
    small=[x for x in range(0,40*U) if free[x]];big=[x for x in range(N-40*U,N+1) if free[x]]
    nums=rnd.sample(small,min(60,len(small)))+rnd.sample(big,min(60,len(big)))+[small[0],small[1],small[2],big[-1],big[-2],N-6,N//2,N//2+1]+[rnd.randrange(40*U,N-40*U) for _ in range(40)]
    lens=[l for l in range(N-36*U,N-41*U,-1) if fl(l)][:40]+[1,2,3,4,N//2,N//2-1,N//2+1,N//2+2]+[rnd.randrange(1,N-39*U) for _ in range(60)]
    # intervals I(z)
    worst=1
    for z in range(36*U,N//2):
        if not fl(N-z) or (z>130*U and z%97):continue
        a,b=I(z)
        for x in {a+1,b-1,(a+b)//2,a+2,b-2}:
            assert 2*(N-z)<=N or (J(x,N-z+x) and J(N-z+x,x) and x>=11*U and z-x>=21*U and abs(x//U-(z-x)//U)<=35),(U,z,x)
    # (S2')
    for x in nums:
        for par in(0,1):
            g=[y for y in range(max(0,x-N//2)//14*14+par,min(N,x+N//2)+1,14) if J(x,y) and J(y,x)];worst=min(worst,14*len(g)/N/2)
    for l in lens:
        for par in(0,1):
            if 2*l<=N:g=[x for x in range(par,N-l+1,14) if J(x,x+l)]*7   # one in seven of each parity, times 7
            else:g=[x for x in pick(I(N-l),par,60) if J(x,x+l) and J(x+l,x)];assert len(g)==len(pick(I(N-l),par,60));continue
            worst=min(worst,len(g)/N)
    # (S3')
    odd=[x for x in nums if x%2];ol=[l for l in lens if l%2];bad=tot=0;cases={}
    def chk(name,E,vals):
        nonlocal bad,tot
        cases[name]=cases.get(name,0)+1;tot+=1
        slots,numb,le,par=vals
        co=any(s in numb for s in slots) or len(set(slots))<len(slots) or len(set(numb))<len(numb) or len(set(le))<len(le) or 0 in le
        if co:bad+=1;return
        assert all(fn(s) for s in slots) and all(fn(s) for s in numb) and all(fl(l) and 2*l<=N for l in le),(name,U,N,vals)
        assert all(v%2==0 for v in par),(name,vals)
        for s,y in E:assert s==y or J(s,y),(name,U,N,E)
    P=lambda r,k=9:pick(r,1,k)
    small2=(3*N/8,7*N/16);long=lambda l:2*l>N
    for sw in(0,1):                              # sw=1: slots and numbers exchanged
        T=(lambda s,n:(s,n)) if not sw else (lambda s,n:(n,s))
        e_=(lambda a,b:(a,b)) if not sw else (lambda a,b:(b,a))
        for _ in range(150):
            u,w=rnd.choice(odd),rnd.choice(odd)
            for p in P(mid(u)):
                for q in P((N/16,N/8)):          # two slots
                    f2=w+q if 2*w<=N else w-q;s,n=T([p+q],[p,f2]);chk('same kind',[e_(p+q,p),e_(u,p),e_(w,f2)],(s,n,[q,abs(u-p)],[p+q,abs(u-p),f2]))
                for q in P(mid(w)):              # slot u, number w
                    s,n=T([q],[p]);chk('slot, number',[e_(q,p),e_(u,p),e_(q,w)],(s,n,[abs(p-q),abs(u-p),abs(w-q)],[p-q,u-p,w-q]))
                l=rnd.choice([l for l in ol if not long(l)])
                for q in P(small2):              # slot u, short length
                    s,n=T([q],[p,q+l]);chk('slot, short length',[e_(q,p),e_(u,p),e_(q,q+l)],(s,n,[abs(p-q),abs(u-p)],[p-q,u-p,q+l]))
        for _ in range(150):
            l=rnd.choice([l for l in ol if long(l)]);l2=rnd.choice([l2 for l2 in ol if not long(l2)]);l3=rnd.choice([l2 for l2 in ol if long(l2)]);w=rnd.choice(odd);k2=rnd.choice([x for x in ol if not long(x) and x!=l2])
            for low in(0,1):                     # p odd at the end where w is; its partner f at the other end is even
                if low!=(2*w<=N):continue
                for p0 in pick(I(N-l),low,9):
                    p,f=(p0,p0+l) if low else (p0+l,p0)
                    for q in P(mid(w)):          # long length, slot w: p slot, q number
                        s,n=T([p],[q,f]);chk('long length, slot',[e_(p,q),e_(p,f),e_(w,q)],(s,n,[abs(p-q),abs(w-q)],[p-q,f,w-q]))
            for p in P(I(N-l)):
                f=p+l
                for q in P(small2):s,n=T([p,q+l2],[q,f]);chk('long, short',[e_(p,q),e_(p,f),e_(q+l2,q)],(s,n,[abs(p-q)],[p-q,f,q+l2]))
                for q in P(I(N-l3)):s,n=T([p,q+l3],[q,f]);chk('long, long',[e_(p,q),e_(p,f),e_(q+l3,q)],(s,n,[abs(p-q)],[p-q,f,q+l3]))
            for p in P(small2):
                for q in P(small2):s,n=T([p,q+l2],[q,p+k2]);chk('short, short',[e_(p,q),e_(p,p+k2),e_(q+l2,q)],(s,n,[abs(p-q)],[p-q,p+k2,q+l2]))
    # (S4')
    m=(3*N/8,5*N/8);t0=co=0
    def sw4(a,y,z,sg,kind):
        nonlocal t0,co
        a1,y2,g=(a+y-z)//2,(a+y+z)//2,(z-y+a)//2
        if a1==a or y2==y or a1==y or (kind!='slots' and y2==a) or (kind!='numbers' and a==y):co+=1;return
        if kind!='slots':assert fn(a)
        if kind!='numbers':assert fn(y)
        assert fn(a1) and fn(y2) and fl(z) and N/8-1<=a1<=7*N/8 and N/8-1<=y2<=7*N/8,(kind,a,y,z)
        for i in range(12):
            t=sg*(N//32+1+(N//32-2)*i//11);y1,a2=a1-t,y-t;t0+=1
            if g+t==0 or abs(t)==abs(g+t):co+=1;continue
            assert fn(y1) and fn(a2) and 2*abs(g+t)<=N and y1!=a2,(kind,a,y,z,t)
            for s,v,l in((a1,y1,abs(t)),(a2,y2,abs(g+t)),(a,y1,abs(g+t)),(a2,y,abs(t)),(a1,y2,z)):assert abs(s-v)==l and (s==v or J(s,v)),(kind,a,y,z,t,s,v)
    for v in nums+[l for l in lens if 2*l<=N]:
        for par in(0,1):
            for r1 in pick(m,par,14):
                if v in nums:
                    for z in pick((0,N/8),(v+r1)%2,14):sw4(v,r1,z,1,'slots');sw4(r1,v,z,1 if 2*v>=N else -1,'numbers')
            if v in lens and 2*v<=N:
                for a in pick(m,par,14):
                    for y in pick(m,(a+v)%2,14):sw4(a,y,v,1,'lengths')
    print('U',U,'N',N,'(S2\') least share %.3f;'%worst,'(S3\')',tot,'choices,',bad,'coincidences,',len(cases),'cases;','(S4\')',t0,'values t,',co,'coincidences: all in range')
import sys
run(int(sys.argv[1]),int(sys.argv[2]))
