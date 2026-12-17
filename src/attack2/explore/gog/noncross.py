import sys,io,contextlib
sys.argv=['x','9']
with contextlib.redirect_stdout(io.StringIO()): exec(open('levels.py').read().replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))",""))
from collections import defaultdict
def cross(pos):
    iv=[(p,p+i+1) for i,p in enumerate(pos)]
    return sum(1 for i in range(len(iv)) for j in range(i) if iv[j][0]<iv[i][0]<iv[j][1]<iv[i][1] or iv[i][0]<iv[j][0]<iv[i][1]<iv[j][1])
for m in range(2,10):
    N=[p for p in level if len(p)==m and cross(p)==0]
    # caterpillar test: remove leaves -> path
    def cat(p):
        A=defaultdict(set)
        for i,q in enumerate(p): A[q].add(q+i+1); A[q+i+1].add(q)
        core=[v for v in A if len(A[v])>1]
        return all(sum(1 for w in A[v] if len(A[w])>1)<=2 for v in core)
    # end-leaf property: label 0 or label m is a leaf on the longest bracket, and removing it keeps non-crossing
    print('m',m,'non-crossing',len(N),'= 2^(m-1)?',len(N)==2**(m-1),'all level 1',all(level[p]==1 for p in N),'all caterpillars',all(cat(p) for p in N))
