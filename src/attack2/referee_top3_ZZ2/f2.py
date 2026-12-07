from common import *
def F2(m):
    L=[]
    for i in range(1,m+1): L.append((6*m+8-i, m+i, 3*m+3+2*i))
    L.append((5*m+7, 2*m+1, 5*m+6))
    L.append((3*m+4, 2*m+2, 3*m+3))
    for j in range(1,m): L.append((7*m+7-j, 2*m+2+j, 3*m+4+2*j))
    L.append((5*m+5, 3*m+2, 5*m+4))
    return L
R=range
bad=0
for m in range(1,1001):
    L=F2(m)
    assert len(L)==2*m+2
    if not valid(L,m): bad+=1; print('invalid from definition',m)
print('definition check m=1..1000: failures',bad)
bad=0
for m in range(1,301):
    P1=[(6*m+8-i, m+i, 3*m+3+2*i) for i in R(1,m+1)]
    P2=[(7*m+7-j, 2*m+2+j, 3*m+4+2*j) for j in R(1,m)]
    S1=(5*m+7,2*m+1,5*m+6); S2=(3*m+4,2*m+2,3*m+3); S3=(5*m+5,3*m+2,5*m+4)
    S=[S1,S2,S3]
    chk=[]
    sec=sorted([l[1] for l in P1+P2+S]); chk.append(('second',sec==list(R(m+1,3*m+3))))
    chk.append(('third P1',sorted(l[2] for l in P1)==list(R(3*m+5,5*m+4,2))))
    chk.append(('third P2',sorted(l[2] for l in P2)==list(R(3*m+6,5*m+3,2))))
    chk.append(('third P1uP2',sorted(l[2] for l in P1+P2)==list(R(3*m+5,5*m+4))))
    chk.append(('third all',sorted(l[2] for l in P1+P2+S)==sorted({3*m+3}|set(R(3*m+5,5*m+5))|{5*m+6})))
    chk.append(('first P1',sorted(l[0] for l in P1)==list(R(5*m+8,6*m+8))))
    chk.append(('first P2',sorted(l[0] for l in P2)==list(R(6*m+8,7*m+7))))
    chk.append(('first all',sorted(l[0] for l in P1+P2+S)==sorted({3*m+4,5*m+5}|set(R(5*m+7,7*m+7)))))
    allv=sorted(l[1] for l in P1+P2+S)+sorted(l[2] for l in P1+P2+S)+sorted(l[0] for l in P1+P2+S)
    chk.append(('partition [m+1,7m+6]',sorted(allv)==list(R(m+1,7*m+7))))
    L3=[abs(l[1]-l[2]) for l in P1+P2+S]; L2=[abs(l[0]-l[1]) for l in P1+P2+S]; L1=[l[0] for l in P1+P2+S]
    chk.append(('L3 set',sorted(abs(l[1]-l[2]) for l in P2)==list(R(m+3,2*m+2)) and sorted(abs(l[1]-l[2]) for l in P1)==list(R(2*m+4,3*m+4))
                and sorted(abs(l[1]-l[2]) for l in S)==sorted([3*m+5,m+1,2*m+2])))
    chk.append(('L2 P1',sorted(l[0]-l[1] for l in P1)==list(R(3*m+8,5*m+7,2))))
    chk.append(('L2 P2',sorted(l[0]-l[1] for l in P2)==list(R(3*m+7,5*m+4,2))))
    chk.append(('L2 P1uP2 + {5m+6}',sorted(l[0]-l[1] for l in P1+P2)==sorted(list(R(3*m+7,5*m+5))+[5*m+6])))
    chk.append(('L2 S',sorted(l[0]-l[1] for l in S)==sorted([m+2,2*m+3,3*m+6])))
    chk.append(('all lengths',sorted(L1+L2+L3)==list(R(m+1,7*m+7))))
    # order
    chk.append(('order P1', all(5*m+8-2*i>2*m+3+i for i in R(1,m+1))))
    chk.append(('order P2', all(5*m+5-2*j>m+2+j for j in R(1,m))))
    chk.append(('order S', all(l[0]-l[1]==abs(l[1]-l[2])+1 for l in S)))
    chk.append(('b<c<a', all(l[1]<l[2]<l[0] for l in P1+P2+S)))
    chk.append(('L1>L2>L3 per leg', all(l[0]>l[0]-l[1]>l[2]-l[1] for l in P1+P2+S)))
    for nme,ok in chk:
        if not ok: bad+=1; print('FAIL',m,nme)
print('set-identity failures m=1..300:',bad)
