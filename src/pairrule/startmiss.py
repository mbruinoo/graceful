# startmiss.py: which start edges admit no chain (explore E output), named by vertices of the decoded tree.
# usage: python3 startmiss.py startedges_N.txt TREE_STRING...
import sys
from canon import decode
from orbits import enc
st={}
for ln in open(sys.argv[1]): w=ln.split(); st[w[0]]=set(w[2:])
for t in sys.argv[2:]:
    n,E=decode(t); A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    miss=[(a,b) for a,b in E if "|".join(sorted([enc(a,b,A),enc(b,a,A)])) not in st.get(t,set())]
    print(t,"edges",' '.join(f'{a}-{b}' for a,b in E),"| start edges with no chain:",miss)
