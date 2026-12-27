# Caterpillars: the classical (Rosa) labelling; every leaf comes off alone from it.  Random caterpillars at 20..200 nodes; the explicit
# one-odd-leaf labelling of the centre with branches of b, 1, 1 leaves for b = 1..399.
import random
def comes_off(E,y,n):
    d=next(abs(p-q) for p,q in E if y in(p,q)); return all((min(e)<y<max(e))==(abs(e[0]-e[1])>d) for e in E if y not in e)
R=random.Random(1); t=0
for n in (20,50,100,200):
    for _ in range(100):
        s=R.randrange(2,n-1); lf=[0]*s
        for _ in range(n-s): lf[R.randrange(s)]+=1
        lf[0]=max(lf[0],1); lf[-1]=max(lf[-1],1); N=s+sum(lf); lo,hi=0,N-1; E=[]; leaves=[]; low=True; me=0; lo=1  # spine node on 0 first
        for i in range(s):
            for _ in range(lf[i]):
                if low: E.append((me,hi)); leaves.append(hi); hi-=1
                else: E.append((lo,me)); leaves.append(lo); lo+=1
            if i<s-1:
                nx=hi if low else lo; E.append((me,nx)); me=nx; low=not low
                if low: lo+=1
                else: hi-=1
        assert sorted(abs(a-b) for a,b in E)==list(range(1,N)); assert all(comes_off(E,y,N) for y in leaves); t+=1
print("caterpillars:",t,"random ones at 20..200 nodes, every leaf comes off alone from the one labelling")
for b in range(1,400):
    n=b+6; B=b+5; w,A,a,Y,y=b-1,b,b+3,b+4,b+2; rest=[q for q in range(n) if q not in(B,w,A,a,Y,y)]
    E=[(w,B),(w,A),(w,Y),(A,a),(Y,y)]+[(q,B) for q in rest]
    assert len(rest)==b and sorted(abs(p-q) for p,q in E)==list(range(1,n)) and comes_off(E,y,n)
print("branches (b,1,1): explicit labelling ok for b = 1..399")
