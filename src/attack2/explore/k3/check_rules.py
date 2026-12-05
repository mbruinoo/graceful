#!/usr/bin/env python3
"""Independent checker for the two explicit growth placements of S(3,2,M) (labels 0..m, m=3M+6).

Rule U (every M >= 2):
  centre 0
  stem A: mid m,   hub 2, leaves {6,8,...,2M+2} and m-4
  stem B: mid m-1, hub 3, leaves 1, {2M+4,...,3M+1} and m-2
  stem C: mid m-3, hub 4, leaves {5,7,...,2M+3}
Rule E (every even M >= 2; one run of unused labels throughout):
  centre 1
  stem X: mid m-M+1, hub 0,   leaves {m-M+2,...,m} and M/2+2
  stem Y: mid m-M,   hub M+4, leaves {3,...,M+3} minus M/2+2
  stem Z: mid m-M-1, hub 2,   leaves {M+5,...,m-M-2}
The checker builds the tree with named vertices, then verifies from scratch:
 (1) the tree is S(3,2,M) (degrees and shape), (2) labels are a bijection onto 0..m,
 (3) edge lengths are 1..m once each, (4) growth: sorted by length descending, every edge
 after the first has exactly one endpoint among the vertices already met; reports max runs.
"""
import sys
def rule_U(M):
    m=3*M+6
    st=[(m,2,list(range(6,2*M+3,2))+[m-4]),
        (m-1,3,[1]+list(range(2*M+4,3*M+2))+[m-2]),
        (m-3,4,list(range(5,2*M+4,2)))]
    return 0,st
def rule_E(M):
    assert M%2==0
    m=3*M+6; x=M//2+2
    st=[(m-M+1,0,list(range(m-M+2,m+1))+[x]),
        (m-M,M+4,[v for v in range(3,M+4) if v!=x]),
        (m-M-1,2,list(range(M+5,m-M-1)))]
    return 1,st
def check(M,c,st):
    m=3*M+6
    # named vertices and edges
    lab={'c':c}; E=[]
    assert len(st)==3
    for i,(mid,hub,lv) in enumerate(st):
        lab[f'm{i}']=mid; lab[f'h{i}']=hub; E.append(('c',f'm{i}')); E.append((f'm{i}',f'h{i}'))
        if len(lv)!=M: return f'stem {i} has {len(lv)} leaves'
        for j,x in enumerate(lv): lab[f'l{i}_{j}']=x; E.append((f'h{i}',f'l{i}_{j}'))
    # (1) shape: n vertices, n-1 edges, connected, degrees
    V=list(lab); n=len(V)
    if n!=3*M+7 or len(E)!=n-1: return 'wrong size'
    adj={v:[] for v in V}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    seen={'c'}; stack=['c']
    while stack:
        v=stack.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w); stack.append(w)
    if len(seen)!=n: return 'not connected'
    if len(adj['c'])!=3: return 'centre degree'
    for i in range(3):
        if len(adj[f'm{i}'])!=2 or len(adj[f'h{i}'])!=M+1: return 'degree'
    # (2) bijection
    if sorted(lab.values())!=list(range(m+1)): return 'labels not a bijection onto 0..m'
    # (3) lengths
    L=[abs(lab[a]-lab[b]) for a,b in E]
    if sorted(L)!=list(range(1,m+1)): return 'lengths not 1..m'
    # (4) growth
    order=sorted(E,key=lambda e:-abs(lab[e[0]]-lab[e[1]]))
    met=set(order[0]); used={lab[v] for v in met}; maxr=0
    for a,b in order[1:]:
        if (a in met)==(b in met): return f'growth fails at edge {a}-{b}'
        met|={a,b}; used|={lab[a],lab[b]}
        free=[x for x in range(m+1) if x not in used]
        r=sum(1 for i,x in enumerate(free) if i==0 or free[i-1]!=x-1); maxr=max(maxr,r)
    return f'ok runs<={maxr}'
if __name__=='__main__':
    top=int(sys.argv[1]) if len(sys.argv)>1 else 200
    bad=0; runsU=set(); runsE=set()
    for M in range(2,top+1):
        r=check(M,*rule_U(M)); bad+=not r.startswith('ok'); runsU.add(r)
        if not r.startswith('ok'): print('U',M,r)
        if M%2==0:
            r=check(M,*rule_E(M)); bad+=not r.startswith('ok'); runsE.add(r)
            if not r.startswith('ok'): print('E',M,r)
    # rule U at M=1 and rule E at odd M are expected to fail; show why
    try: print('U at M=1:',check(1,*rule_U(1)))
    except Exception as e: print('U at M=1: cannot build',e)
    print(f'checked M=2..{top}: failures={bad}; rule U results {sorted(runsU)}; rule E results {sorted(runsE)}')
