# direct random test of Lemma 10 (existence), own search: digit by digit depth-first, k=3t+5
import random
def solve(a,b,h,k,marked,rng):
    w=3**k
    D=lambda n,j:(n//3**j)%3
    # choose x1 low digit first; c=x1+dirs, d: y2=d+dirs, etc. Work mod 3^(j+1), verify ranges at the end
    order=[0,1,2]
    best=[0]
    def rec(j,x1,c,d,c2,d2):
        best[0]+=1
        if best[0]>200000: return None
        M=3**j
        if j==k:
            y1=a-x1;y2=b-x1;x2=h-y1
            u=d+y2-c;v=b-u;u2=d2+y1-c2;v2=h-u2
            if all(0<=z<w for z in(y1,y2,x2,u,v,u2,v2)): return x1,x2,y1,y2,c,d,u,v,c2,d2,u2,v2
            return None
        ch=[(e,p,q_,r,s) for e in order for p in ((1,) if j in marked else(1,2)) for q_ in ((1,) if j in marked else(1,2)) for r in ((1,) if j in marked else(1,2)) for s in ((1,) if j in marked else(1,2))]
        rng.shuffle(ch)
        for e,p,q_,r,s in ch:
            X1=x1+e*M;M3=3*M
            y1=(a-X1)%M3;y2=(b-X1)%M3;x2=(h-(a-X1))%M3
            C=c+((e+p)%3)*M
            # base edge (d,y2): y2_j=d_j+dir ; (x2,c'): c'_j=x2_j+dir ; (d',y1)
            Dd=d+((D(y2,j)-q_)%3)*M
            C2=c2+((D(x2,j)+r)%3)*M
            D2=d2+((D(y1,j)-s)%3)*M
            u=(Dd+y2-C)%M3;v=(b-u)%M3;u2=(D2+y1-C2)%M3;v2=(h-u2)%M3
            du=(D(v,j)-D(u,j))%3;dv=(D(v2,j)-D(u2,j))%3
            if j in marked:
                if du!=1 or dv!=1: continue
            elif du==0 or dv==0: continue
            z=rec(j+1,X1,C,Dd,C2,D2)
            if z: return z
        return None
    return rec(0,0,0,0,0,0)
def base(x,y,k,marked):
    return all((lambda t:t==1 if j in marked else t in(1,2))((y//3**j-x//3**j)%3) for j in range(k))
rng=random.Random(5);ok=fail=0
import sys;sys.setrecursionlimit(10000)
for t in range(300):
    T=rng.choice([1,2,4,7]);k=3*T+5;w=3**k;q=(w-1)//2;marked=set(range(2,3*T,3))
    while 1:
        a=rng.randrange(q,3*q+w//18);b=rng.randrange(-(-5*w//9),13*w//9);h=rng.randrange(-(-2*w//3),4*w//3);g=b+h-a
        if abs(a-b)<=w/4 and 2*w/3<=g<4*w/3: break
    z=solve(a,b,h,k,marked,rng)
    if not z: fail+=1;print('none/slow',T,a/w,b/w,h/w);continue
    x1,x2,y1,y2,c,d,u,v,c2,d2,u2,v2=z
    B=lambda x,y:base(x,y,k,marked)
    assert B(x1,c)and B(d,y2)and B(u,v)and B(x2,c2)and B(d2,y1)and B(u2,v2)
    old=[(x1,c),(d,y2),(u,v),(x2,c2),(d2,y1),(u2,v2)];new=[(d,v),(u,c),(d2,v2),(u2,c2),(x1,y1),(x2,y2)]
    assert sorted(x for x,_ in old)==sorted(x for x,_ in new) and sorted(y for _,y in old)==sorted(y for _,y in new)
    assert sorted([x+y for x,y in old]+[a,g])==sorted([x+y for x,y in new]+[b,h]);ok+=1
print(ok,fail)
