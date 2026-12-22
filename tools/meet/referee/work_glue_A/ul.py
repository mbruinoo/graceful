# ul.py make FILE > cands : for each rooted string its free tree T; one line "tree-id candidate" per leaf class l: candidate = (T - l, neighbour of l)
# ul.py read CANDS RES : trees with a good leaf found / none found
import sys
from cover import parse,enc,free
sys.setrecursionlimit(9999)
if sys.argv[1]=='make':
    seen=set()
    for t in open(sys.argv[2]):
        A=parse(t.strip());f=free(A)
        if f in seen:continue
        seen.add(f);c={enc([[z for z in a if z!=x] for a in A],A[x][0]) for x in range(len(A)) if len(A[x])==1}
        for q in sorted(c):print(f,q)
else:
    ok={l.split()[0] for l in open(sys.argv[3]) if 'FOUND' in l};g={}
    for l in open(sys.argv[2]):f,q=l.split();g.setdefault(f,[]).append(q in ok)
    print(sys.argv[2],'trees',len(g),'with a good leaf',sum(any(x) for x in g.values()),'| leaf classes',sum(map(len,g.values())),'good',sum(map(sum,g.values())))
    for f,x in g.items():
        if not any(x):print('  undecided',f)
