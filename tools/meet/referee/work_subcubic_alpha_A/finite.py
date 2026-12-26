"""Is the set of rejected words containing L or C finite? A word is a path; it can be pumped iff its path meets a state on a cycle of live states.
Test: no live path both contains a move by L or C and meets a cycle."""
import sys,itertools
from closure import *
al='0LPC';E,S,F,W=load(sys.argv[1:]);o,s=automaton(E,S,F,W,al,6);live,cyc,good=rejected(o,s,al)
L=set(live)
# product with a flag "L or C used"; transitions kept: into live states, or final moves that reject
G={}
for i in live:
    for c,(j,ok) in zip(al,s[i]):
        if j in L:G.setdefault(i,[]).append((j,c in'LC'))
def reach(st,flagged=None):
    seen=set(st);q=list(st)
    for v in q:
        for j,_ in G.get(v,[]):
            if j not in seen:seen.add(j);q.append(j)
    return seen
true=[i for i in live if i in reach([j for j,_ in G.get(i,[])])]
print('live states',len(live),'on a cycle',len(true))
after=reach(true)
bad=[(i,c) for i in after for c,(j,ok) in zip(al,s[i]) if c in'LC' and (j in L or not ok)]
print('moves by L or C that keep a rejected word possible, after a cycle:',len(bad),bad[:5])
back=set(true)
ch=True
while ch:
    ch=False
    for i in G:
        if i not in back and any(j in back for j,_ in G[i]):back.add(i);ch=True
bad2=[(i,j) for i in back for j,lc in G.get(i,[]) if lc and j in back]
print('moves by L or C before a cycle:',len(bad2))
o2,_=words(s,good,al,60);x=sorted((w for w in o2 if set(w)-set('0P')),key=len);print('rejected with L or C, to 60 letters:',len(x),'longest',len(x[-1]))
open(sys.argv[1]+'.lc','w').write('\n'.join(x)+'\n')
