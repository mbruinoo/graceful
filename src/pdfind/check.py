#!/usr/bin/env python3
"""check.py < results: plain checker, from the definition only (imports nothing of ours).
Lines "TREE FOUND pos0 pos1 ..." : TREE = nested brackets with v the outermost node, pos_i = slot of the i-th node in reading order.
Tests: v on slot 0, slots 0..m-1 once each, brackets 1..m-1 once each; then takes leaves off and recounts.  Symmetry: two leaves are alike iff
the tree with the first leaf marked and the tree with the second marked have the same sorted code (v stays the root)."""
import sys
from itertools import combinations
sys.setrecursionlimit(10000)
def tree(s):
    up={};path=[];k=0
    for c in s:
        if c=='(':
            if path: up[k]=path[-1]
            path.append(k);k+=1
        elif c==')': path.pop()
    return k,up
def graceful(where,brs):
    order=sorted(where.values());rank={s:i for i,s in enumerate(order)}
    L=sorted(abs(rank[where[a]]-rank[where[b]]) for a,b in brs)
    return L==list(range(1,len(where)))
def marked(m,up,x):
    ch={i:[] for i in range(m)}
    for i,p in up.items(): ch[p].append(i)
    def f(i): return ('*' if i==x else '')+'('+''.join(sorted(f(j) for j in ch[i]))+')'
    return f(0)
def verdict(s,pos):
    m,up=tree(s)
    if len(pos)!=m or sorted(pos)!=list(range(m)) or pos[0]!=0: return 'not a line'
    W=dict(enumerate(pos));B=[(a,b) for a,b in up.items()]
    if not graceful(W,B): return 'not graceful'
    leaves=[i for i in range(1,m) if i not in up.values()]
    def off(S): return graceful({i:p for i,p in W.items() if i not in S},[e for e in B if e[0] not in S])
    if m==2: return 'ok'
    alone={y for y in leaves if off({y})};good=set(alone)
    rest=[y for y in leaves if y not in alone]
    for y,z in combinations(rest,2):
        if off({y,z}): good|={y,z}
    byclass={}
    for y in leaves: byclass.setdefault(marked(m,up,y),[]).append(y)
    bad=[c for c in byclass.values() if not good&set(c)]
    return 'ok' if not bad else f'{len(bad)} of {len(byclass)} classes not served'
if __name__=='__main__':
    n=b=0
    for l in sys.stdin:
        w=l.split()
        if 'FOUND' not in w: continue
        i=w.index('FOUND');r=verdict(w[0],[int(x) for x in w[i+1:]]);n+=1
        if r!='ok': b+=1;print('BAD',r,l.strip()[:200])
    print(n,'lines checked,',b,'bad')
