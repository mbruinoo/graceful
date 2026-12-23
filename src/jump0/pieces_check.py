# Reads DUMP lines of pieces.cpp and checks from the definitions: graceful tree; pieces are caterpillars; cut edges have lengths n - (nodes in the first j pieces).
import sys
good=bad=0
for l in sys.stdin:
    if not l.startswith('P '): continue
    a,rest=l.split(' N ');b,rest=rest.split(' L ');la,ed=rest.split(' E ')
    if int(a.split()[1])<0: continue
    first=list(map(int,b.split()));lab=list(map(int,la.split()));E=[(*map(int,t.rstrip('c').split('-')),t[-1]=='c') for t in ed.split()];n=len(lab)
    ok=sorted(lab)==list(range(n)) and len(E)==n-1 and sorted(abs(lab[x]-lab[y]) for x,y,_ in E)==list(range(1,n))
    c=list(range(n))
    def comp(es):
        c=list(range(n))
        for x,y in es: 
            p,q=c[x],c[y]; c=[p if z==q else z for z in c]
        return c
    ok=ok and len(set(comp([e[:2] for e in E])))==1
    k=[e[:2] for e in E if not e[2]]; c=comp(k); ad=[[] for _ in range(n)]
    for x,y in k: ad[x].append(y); ad[y].append(x)
    ok=ok and all(sum(len(ad[y])>1 for y in ad[x])<=2 for x in range(n)) and len({c[z] for z in first})==len(first)==len(set(c))
    s=0;need=set()
    for z in first[:-1]: s+=c.count(c[z]); need.add(n-s)
    ok=ok and need=={abs(lab[x]-lab[y]) for x,y,t in E if t}
    good+=ok;bad+=not ok
print('good',good,'bad',bad)
