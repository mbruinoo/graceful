#!/usr/bin/env python3
"""chk1.py < results: from the definition only. Lines 'TREE time FOUND p0 p1 ..' with one leaf marked *: v on 0, slots 0..m-1, lengths 1..m-1 once each, and again after the marked leaf is taken off."""
import sys
def ok(pos,E):
    r={s:i for i,s in enumerate(sorted(pos.values()))};return sorted(abs(r[pos[a]]-r[pos[b]]) for a,b in E)==list(range(1,len(pos)))
n=b=o=0;w=0.
for l in sys.stdin:
    f=l.split()
    if 'FOUND' not in f: o+=1;print('OPEN',f[0]);continue
    p=[int(x) for x in f[f.index('FOUND')+1:]];st=[];E=[];k=0;y=None
    for c in f[0]:
        if c=='(':
            if st:E.append((st[-1],k))
            st.append(k);k+=1
        elif c=='*':y=st[-1]
        else:st.pop()
    pos=dict(enumerate(p));good=len(p)==k and sorted(p)==list(range(k)) and p[0]==0 and y and all(a!=y for a,_ in E) and ok(pos,E)
    if good: pos.pop(y);good=ok(pos,[e for e in E if y not in e])
    n+=1;b+=not good;w=max(w,float(f[1].rstrip('s')))
    if not good:print('BAD',l.strip()[:150])
print(n,'lines checked,',b,'bad,',o,'open, slowest',w,'s')
