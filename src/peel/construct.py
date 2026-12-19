"""Explicit line  A L B y^b w x^a  (slots 0,1,2,3..b+2,b+3,b+4..a+b+3); claim: graceful and L peels with d=b+2.
A=centre of the a leaves x, B=centre of the b leaves y, w=middle, L=new leaf on w. Checked directly for all 1<=a,b<=N."""
import sys
from peeld import tree, check_peel
def line(a, b):
    n, E = tree(a, b)
    pos = [0]*n
    pos[0]=0; pos[3]=1; pos[1]=2; pos[2]=b+3
    for i in range(b): pos[4+a+i] = 3+i
    for i in range(a): pos[4+i] = b+4+i
    return pos, n, E
if __name__ == "__main__":
    N = int(sys.argv[1]); bad = []
    for a in range(1, N+1):
        for b in range(1, N+1):
            pos, n, E = line(a, b)
            graceful = sorted(abs(pos[u]-pos[v]) for u,v in E) == list(range(1, n)) and sorted(pos)==list(range(n))
            if not (graceful and check_peel(pos, n, E)): bad.append((a,b))
    print("N =", N, "failures:", bad)
