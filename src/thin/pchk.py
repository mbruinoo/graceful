# pchk.py FILE: separate check of the lines written by parg (OUTF): v on slot 0, graceful, and every leaf class (symmetries of (T, v)) has a leaf that comes off alone or in a true pair leaving a graceful line
import sys
from collections import Counter
sys.setrecursionlimit(9999)
c=Counter();bad=0
for l in open(sys.argv[1]):
    p=l.split('|')
    if not l.startswith('FOUND'): continue
    v=int(p[0].split()[2]);E=[tuple(map(int,e.split('-'))) for e in p[1].split()];o=list(map(int,p[2].split()));n=len(o)
    A={x:[] for x in o}
    for a,b in E:A[a].append(b);A[b].append(a)
    def off(S):
        q=[x for x in o if x not in S];s={x:i for i,x in enumerate(q)}
        return sorted(abs(s[a]-s[b]) for a,b in E if a in s and b in s)==list(range(1,len(q)))
    ok=o[0]==v and sorted(o)==list(range(n)) and len(E)==n-1 and off(())
    f=lambda x,q:'('+''.join(sorted(f(y,x) for y in A[x] if y!=q))+')'
    name={}
    def walk(x,q,s):
        name[x]=s+'/'+f(x,q)
        for y in A[x]:
            if y!=q: walk(y,x,name[x])
    walk(v,-1,'')
    lf=[x for x in o if len(A[x])==1 and x!=v];one=[x for x in lf if off((x,))];g={name[x] for x in one};r=[x for x in lf if x not in one]
    for i,x in enumerate(r):
        for y in r[:i]:
            if (name[x] not in g or name[y] not in g) and off((x,y)): g|={name[x],name[y]}
    ok&= g=={name[x] for x in lf}
    c[n]+=ok;bad+=not ok
print('lines that pass, by dots:',dict(c),'fail',bad)
