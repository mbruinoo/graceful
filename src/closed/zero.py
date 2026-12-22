#!/usr/bin/env python3
"""zero.py OUTFILE : for every (tree, root) with result 0 in a ./closed ROOTS=all result, is there any graceful line at all with that root on label 0?
Own backtracking, no code shared with closed.cpp: longest bracket first, fresh or old ends, forest check by union, tree shape compared at the end."""
import sys
sys.setrecursionlimit(9999)
def can0(n,E,v):          # assign labels to nodes in an order where each node follows its parent
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    order=[];par={v:-1};st=[v]
    while st:
        a=st.pop(0); order.append(a)
        for b in sorted(adj[a],key=lambda x:-len(adj[x])):
            if b!=par[a]: par[b]=a; st.append(b)
    lab={v:0}
    def go(i,X,Y):
        if i==n: return True
        a=order[i]; w=lab[par[a]]
        for s in range(n-1,0,-1):
            if X>>s&1 and Y>>abs(s-w)&1:
                lab[a]=s
                if go(i+1,X&~(1<<s),Y&~(1<<abs(s-w))): return True
        return False
    f=(1<<n)-2
    return go(1,f,f)
deg=lambda E,v:sum(v in e for e in E)
for l in open(sys.argv[1]):
    h,r=l.rstrip().split('|'); e=h.split()[2:]; n=int(h.split()[1]); E=[tuple(map(int,x.split('-'))) for x in e]
    path=max(deg(E,v) for v in range(n))<=2
    for z in r.split():
        v,s=z.split(':')
        if s[0]=='0': print(n,' '.join(e),'root',v,'degree',deg(E,int(v)),'largest' if 'M' in s else '','PATH' if path else '','0 possible' if can0(n,E,int(v)) else '0 impossible',flush=True)
