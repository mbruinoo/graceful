# shapes.py KIND ..: rooted trees with the root v of largest degree, made to hurt PD
#  stars D : v with D branches, each a star of 0..D-1 leaves or a leaf  (all multisets)
#  two D1 L i : v of degree D1 and a second dot u of the same degree at distance L, v's and u's other branches leaves, i of v's leaves made legs of 2
#  sub N C S : random trees on N dots with largest degree 3, C of them, seed S, root = random dot of degree 3
#  deg N D C S : the same with largest degree D (random attachment, degree capped)
import sys,random,itertools
sys.setrecursionlimit(9999)
from split_lib import enc
a=sys.argv
st=lambda k:'('+'()'*k+')'
if a[1]=='stars':
    D=int(a[2])
    for q in itertools.combinations_with_replacement(range(D),D):
        print('('+''.join(st(x) for x in sorted(q,reverse=True))+')')
if a[1]=='two':
    D,L,i=map(int,a[2:5]);print('('+'('*L+'()'*(D-1)+')'*L+'(())'*i+'()'*(D-1-i)+')')
if a[1] in('sub','deg'):
    N=int(a[2]);D=3 if a[1]=='sub' else int(a[3]);C,S=map(int,a[-2:]);R=random.Random(S);out=set()
    while len(out)<C:
        A=[[] for _ in range(N)];ok=[0];g=R.choice([0,0,.5,.8])
        for x in range(1,N):
            p=x-1 if x>1 and R.random()<g and len(A[x-1])<D else R.choice(ok)
            A[p].append(x);A[x].append(p);ok=[y for y in range(x+1) if len(A[y])<D]
        m=[x for x in range(N) if len(A[x])==D]
        if m: out.add(enc(A,R.choice(m)))
    print('\n'.join(sorted(out)))
