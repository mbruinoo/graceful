"""base.py cert/tN.txt b [k] : the start line (or line k, counted on through later turns) of the certificate with a zigzag of b nodes round it, as walks for ./down; base.py check b < tower"""
import sys
from check import load,ring
if sys.argv[1]!='check':
    t,T=load(sys.argv[1]);b=int(sys.argv[2]);k=int(sys.argv[3]) if len(sys.argv)>3 else 0;q,k=divmod(k,len(T)-1);X=T[k][1];ty=len(T[-1][1])-len(T[0][1])-2*t-1
    for _ in range(q):X=ring(X,t,ty)
    m=len(X);lo=1;hi=b+m;B=[]
    for i in range(1,b+1):
        if i%2:B.append(hi);hi-=1
        else:B.append(lo);lo+=1
    print(*[hi-z for z in X],'|',*B)
else:
    prev=None;n3=0;L=sys.stdin.read().split('\n');assert L[0].startswith('TOWER')
    for l in L[1:]:
        if not l.strip(): continue
        o=l[0];W=[list(map(int,p.split())) for p in l[1:].split('|')[1:]];E={}
        for w in W:
            q=0
            for r in w: assert abs(q-r) not in E;E[abs(q-r)]=min(q,r);q=r
        n=1+sum(map(len,W));assert sorted(sum(W,[0]))==list(range(n)) and sorted(E)==list(range(1,n))
        g=sorted(map(len,W))
        if o=='s': assert n==2
        elif o=='3': assert g==prev[1] and sum(E[k]!=prev[0][k] for k in E)<=3;n3+=1
        else:
            ok=False
            for k,w in enumerate(W):
                y=w[-1];U=[[z-(z>y) for z in (u if j!=k else u[:-1])] for j,u in enumerate(W)];F={}
                for u in U:
                    q=0
                    for r in u:F[abs(q-r)]=min(q,r);q=r
                ok|=F==prev[0]
            assert ok
        prev=(E,g)
    b=int(sys.argv[2]);t=b//2;_,T=load(f'cert/t{t}.txt');ty=len(T[-1][1])-len(T[0][1])-2*t-1;hit=False
    for q in range(3):
        for _,X in T:
            for _ in range(q): X=ring(X,t,ty)
            m=len(X);lo=1;hi=b+m;B=[]
            for i in range(1,b+1):
                if i%2:B.append(hi);hi-=1
                else:B.append(lo);lo+=1
            hit|=sorted(map(tuple,W))==sorted([tuple(B),tuple(hi-z for z in X)])
    assert hit
    print('checked: from the edge to legs',g[::-1],'with',n3,'3-steps, last line belongs to the turn for depth',t)
