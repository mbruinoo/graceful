#!/usr/bin/env python3
"""chkup.py K < results of up: from the definition: takes the steps back one by one (each at most K nodes, the rest a tree with v), graceful and v on slot 0 every time."""
import sys
K=int(sys.argv[1]);RULE=sys.argv[2] if len(sys.argv)>2 else "";n=b=o=0;w=0.;H={}
def named(pos,par): # leaves the rule may name
    if RULE=='deep':
        d={}
        for x in sorted(pos):d[x]=d[par[x]]+1 if x else 0
        return [x for x in d if d[x]==max(d.values())]
    sz={x:1 for x in pos}
    for x in sorted(pos,reverse=True):
        if x:sz[par[x]]+=sz[x]
    cur=[0]
    while sz[cur[0]]>1:
        k=[y for y in pos if y and par[y] in cur];m=max(sz[y] for y in k);cur=[y for y in k if sz[y]==m]
    return cur
def ok(pos,par):
    r={s:i for i,s in enumerate(sorted(pos.values()))};return r[pos[0]]==0 and sorted(abs(r[pos[a]]-r[pos[par[a]]]) for a in pos if a)==list(range(1,len(pos)))
for l in sys.stdin:
    f=l.split()
    if 'FOUND' not in f:o+=1;print('OPEN',f[0][:130],*f[2:]);continue
    i=f.index('FOUND');j=f.index('|');P=[int(x) for x in f[i+1:j]];S=[[int(y) for y in x.split(',')] for x in f[j+1:]]
    st=[];par=[]
    for c in f[0]:
        if c=='(':par.append(st[-1] if st else -1);st.append(len(par)-1)
        elif c==')':st.pop()
    pos=dict(enumerate(P));g=sorted(P)==list(range(len(par))) and ok(pos,par)
    for s in reversed(S):
        H[len(s)]=H.get(len(s),0)+1
        if len(s)>K:g=False
        if RULE and not set(s)&set(named(pos,par)):g=False
        for x in s:pos.pop(x,None)
        g=g and all(par[x] in pos for x in pos if x) and ok(pos,par)
    g=g and list(pos)==[0];n+=1;b+=not g;w=max(w,float(f[1].rstrip('s')))
    if not g:print('BAD',l[:120])
print(n,'builds checked,',b,'bad,',o,'open, slowest',w,'s; steps by size',sorted(H.items()))
