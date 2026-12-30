"""The two families of El-Zanati, Kenig, Vanden Eynden 2000 (own code from their formulas): are they right, and do the leg spiders obey the two-block rule in some cutting order?"""
import sys
sys.setrecursionlimit(10000)
def lab(m):
    if m%3==2:
        x,y,z=lab(m-1); return x+1,[a+1 for a in y]+[0],[a+1 for a in z]+[2*m]
    k=1+3*m//4; y=[];z=[]
    for i in range(1,m+1):
        y.append(i+i//3-1)
        if i==m: z.append(4*m//3)
        elif (i<k and i%2) or (i>=k and (i-m)%2==0): z.append(2*i)
        else: z.append(2*m-i+1+i//3)
    return 2*m,y,z
def runs(E): return bin(E&~(E<<1)).count('1')
def order(m,legs,maxr=2):
    E=0
    for p in legs: E|=1<<p[0]|1<<p[1]
    dead=set();calls=[0]
    def go(E,left):
        if runs(E)>maxr or E in dead: return None
        if len(left)==1: return []
        calls[0]+=1
        if calls[0]>200000: return 'cap'
        for i in left:
            r=go(E&~(1<<legs[i][0]|1<<legs[i][1]),left-{i})
            if r=='cap': return r
            if r is not None: return [i+1]+r
        dead.add(E);return None
    return go(E,frozenset(range(m)))
for m in list(range(2,22))+[30,31,32,60]:
    x,y,z=lab(m); assert sorted([x]+y+z)==list(range(2*m+1))
    legs=[(x-a,b-a) for a,b in zip(y,z)]
    assert sorted(sum(legs,()))==list(range(1,2*m+1)) and all(p[0]>0 and p[1]>0 for p in legs)
    r=order(m,legs); r3=order(m,legs,3) if not r or r=='cap' else ''
    print(m,x,'2 blocks:',r if not isinstance(r,list) or m<9 else 'yes','| 3 blocks:',(r3 if not isinstance(r3,list) else 'yes'),flush=True)
def B(m,n):
    v={'x':2*n+4,1:0,2:1,3:3}; Z={1:[2]+[2*n+j+3 for j in range(2,m+1)],2:[2*j+3 for j in range(1,n+1)],3:[2*j+2 for j in range(1,n+1)]}
    al=[2*n+4,0,1,3]+sum(Z.values(),[]); assert sorted(al)==list(range(m+2*n+4))
    assert sorted([2*n+4-v[i] for i in (1,2,3)]+[a-v[i] for i in Z for a in Z[i]])==list(range(1,m+2*n+4))
for m in range(1,30):
    for n in range(1,30): B(m,n)
print('B ok')
