# anat.py FILE: anatomy of found par-universal lines: served alone / in pairs, partner kinds, all single-peelable leaves, share of brackets over the most crowded gap
import sys
from collections import Counter
C=Counter(); rows=[]
for l in open(sys.argv[1]):
    p=[q.split() for q in l.split('|')]
    if p[0][0]!='FOUND': continue
    v=int(p[0][2]); E=[tuple(map(int,e.split('-'))) for e in p[1]]; o=[int(x) for x in p[2]]; n=len(o); pos={x:i for i,x in enumerate(o)}; par={b:a for a,b in E}; kids=Counter(a for a,b in E)
    br=[(min(pos[a],pos[b]),max(pos[a],pos[b])) for a,b in E]; cov=[sum(a<g<=b for a,b in br) for g in range(1,n)]
    al=sum(int(q[2])<0 for q in p[4:]); zs=[int(q[2]) for q in p[4:] if int(q[2])>=0]
    for z in zs: C['partner spare' if par[z]==v else 'partner other']+=1
    lv=[y for y in range(n) if y!=v and not kids[y]]
    def sing(y): x=pos[y]; d=abs(x-pos[par[y]]); return all((a<x<b)==(b-a>d) for a,b in br if b-a!=d)
    s=[y for y in lv if sing(y)]
    # sorted gaps
    sg=0
    for g in range(1,n+0):
        L=sorted((b-a for a,b in br if a<g<=b)); sg+= L==list(range(n-len(L),n))
    s1=''.join('v' if o[i]==v else ('S' if o[i] in s else 'l') if o[i] in lv else '.' for i in range(n))
    rows.append((p[0][1],n,len(p)-4,al,len(zs),len(set(zs)),len(s),len(lv),max(cov)/(n-1),sg,s1))
for r in rows: print('id %s n %d K %d alone %d pair %d partners %d | single leaves %d of %d | max cover %.2f sorted gaps %d %s'%r)
print(C)
