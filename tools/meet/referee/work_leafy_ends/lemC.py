# Lemma C tables and blocks, Lemma D rows; own code
T9=[5,6,2,8,4,7,0,3,1]
T27=[14,12,15,16,11,17,10,24,25,23,26,7,8,13,21,19,5,22,20,18,3,9,2,6,4,0,1]
def theta(k):
    bl=[2]*(k//2)
    if k%2: bl[-1]=3
    w=3**k;out=[]
    for p in range(w):
        r=0;off=1
        for b in bl:
            M=3**b;r+=(T9 if b==2 else T27)[p//off%M]*off;off*=M
        out.append(r)
    return out
for k in range(2,12):
    w=3**k;q=w//2;t=theta(k)
    assert sorted(t)==list(range(w)) and t[q]==q and sorted(p+x for p,x in enumerate(t))==list(range(q,3*q+1)),k
    print('theta ok k',k)
assert not any(sorted(p+x for p,x in enumerate(s))==[1,2,3] and s[1]==1 for s in ([0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]))
# Lemma D: simulate with real numbers on two sides
import random
for trial in range(400):
    k=random.choice((2,3,4,5));w=3**k;q=w//2;t=theta(k)
    H=random.randrange(8);c=[random.choice((0,0,1,2,w,3*w+1)) for _ in range(H+1)]
    A=[0,0];side=0;F=q;cur=list(range(w));A[0]=w   # balance: row starts A0=0, other side first free 0
    start=0;other=0;F=0+0+q;used=[]
    for j,cj in enumerate(c):
        n=w+cj;new=list(range(other,other+n))
        e=[(q,i) for i in range(cj)]+[(p,cj+t[p]) for p in range(w)]
        pl=sorted(cur[p]+new[x] for p,x in e)
        assert pl==list(range(F,F+len(e)));F+=len(e)
        deg={}
        for p,x in e: deg[p]=deg.get(p,0)+1
        assert deg[q]==1+cj
        other=start+len(cur) if False else cur[-1]+1;cur=new[cj:];start=cur[0]
        assert F==cur[0]+other+q,(trial,j)
print('lemma D ok')
