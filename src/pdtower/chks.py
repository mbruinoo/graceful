#!/usr/bin/env python3
"""chks.py < results of out/seq: from the definition only: v on 0, all slots, all lengths once; take off a, then b, ...: lengths 1..k once each every time. OPEN lines are listed."""
import sys
def ok(pos,E):
    r={s:i for i,s in enumerate(sorted(pos.values()))};return sorted(abs(r[pos[a]]-r[pos[b]]) for a,b in E)==list(range(1,len(pos)))
n=b=o=0;w=0.;q='-q' in sys.argv
for l in sys.stdin:
    f=l.split()
    if 'FOUND' not in f:
        o+=1
        if not q or o<=12: print('OPEN',f[0][:150])
        continue
    p=[int(x) for x in f[f.index('FOUND')+1:]];st=[];E=[];k=0;M={}
    for c in f[0]:
        if c=='(':
            if st:E.append((st[-1],k))
            st.append(k);k+=1
        elif c==')':st.pop()
        else:M[c]=st[-1]
    pos=dict(enumerate(p));good=len(p)==k and sorted(p)==list(range(k)) and p[0]==0 and ok(pos,E)
    for c in sorted(M):
        y=M[c]
        if not good: break
        good=y>0 and all(a!=y for a,_ in E);pos.pop(y);E=[e for e in E if y not in e];good=good and (len(pos)<2 or ok(pos,E))
    n+=1;b+=not good;w=max(w,float(f[1].rstrip('s')))
    if not good:print('BAD',l.strip()[:150])
print(n,'lines checked,',b,'bad,',o,'open, slowest',w,'s')
