# fam2.py twin N : root with two equal branches; fam2.py rand N COUNT SEED : random branches, at most 3 edges at a node
import sys,random
from fam import few,canon
nm,n=sys.argv[1],int(sys.argv[2])
if nm=='twin': L=['('+a+a+')' for a in few((n-1)//2,99)]
else:
    random.seed(int(sys.argv[4]));L=set()
    while len(L)<int(sys.argv[3]):
        ad=[[] for _ in range(n)];w=random.choice((1,3,9))  # w: how much a node with one edge is preferred
        for v in range(1,n):
            c=[u for u in range(v) if len(ad[u])<3-(u==0)];u=random.choices(c,[w if len(ad[u])<2 else 1 for u in c])[0];ad[u].append(v);ad[v].append(u)
        L.add(canon(ad,0))
print('\n'.join(L))
