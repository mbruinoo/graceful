# Reachable used-sets of the balance game, layer by layer (small n), for pattern hunting.
import sys
from math import comb
def reach(n):
    m=n-1; layers=[{frozenset([0,m])}]
    for k in range(m-1,0,-1):
        nx=set()
        for S in layers[-1]:
            for x in range(1,m):
                if x in S: continue
                if (x+k in S) or (x-k in S): nx.add(S|{x})
        layers.append(nx)
    return layers
if __name__=="__main__":
    for n in range(4,int(sys.argv[1])+1):
        L=reach(n); I=n-2
        print(n,[len(l) for l in L], sum(len(l) for l in L))
