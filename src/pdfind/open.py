# open.py: the undecided cases on record.  gA: two combs on 24 nodes (8 spine nodes, teeth of 2 edges, v the third or fourth spine node), S(3,4,5,6,10) bare, with two spares, with two leaves on the last tip
# leg: src/bigpar's two-leg trees at 26, 27, 28 nodes that fail LAST(2); kill: its 3 open killers (92 inputs); s100: src/thin's three-legged spiders at 60, 80, 100 nodes
import sys
from pdlib import canon
leg=lambda l,e='':'('*l+e+')'*l
def comb(n,t,v):
    E=[(i,i+1) for i in range(n-1)];k=n
    for i in range(n):
        p=i
        for _ in range(t): E.append((p,k));p=k;k+=1
    return canon(E,v)
if sys.argv[1]=='gA':
    print(comb(8,2,2));print(comb(8,2,3));L=''.join(leg(l) for l in (3,4,5,6))
    print('('+L+leg(10)+')');print('('+L+leg(10)+'()())');print('('+L+leg(10,'()()')+')')
if sys.argv[1]=='kill':                              # reads the "v y edges" lines of src/bigpar/killers.py
    for l in sys.stdin:
        w=l.split();print(canon([tuple(map(int,e.split('-'))) for e in w[2:]],int(w[0])))
