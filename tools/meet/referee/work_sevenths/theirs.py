# cross-check (not from the text): the writer's two closed-form numberings, for large sizes, under my checker
import sys
from lib import *
src=open('/home/user/graceful/src/blurred/five7/recipe.py').read()
def cut(name):
    i=src.index('def '+name+'(');j=src.index('\ndef ',i+4); return src[i:j]
ns={'T':T,'alpha':alpha}
for f in ('colour','reverse','comet','rs_tree'): exec(cut(f).split('\n# ')[0],ns)
def go(q,r,s):
    n,E=endtree(0,q,r,s,0)
    adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v);adj[v].add(u)
    v=1;Q=[];R=[];S=[]
    for _ in range(q): Q.append((v,v+1,v+2));v+=3
    for _ in range(r): R.append((v,v+1,v+2));v+=3
    for _ in range(s): S.append((v,v+1));v+=2
    col=ns['colour'](adj)
    g=ns['comet'](0,S,col) if s else ns['rs_tree'](0,Q,R,col)
    d=size(n,E,[g[i] for i in range(n)],0)
    assert d>=(T(s) if s else alpha(q,r)),(q,r,s,d)
for q in range(0,101):
    for r in range(0,101):
        if q+r: go(q,r,0)
for s in range(1,601): go(0,0,s)
print("writer's numberings ok: q,r<=100, s<=600")
