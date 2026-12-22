#!/usr/bin/env python3
"""ul.py LIST SEC..: the form "some leaf on slot 0".  A leaf l with neighbour p on the end strips off, so the form asks for one leaf l such that T - l has a PD line with p on slot 0.
Tries every leaf class of every tree of LIST at once, SEC seconds each, tips of long bare legs first; a tree is done at the first success.  Prints T rooted at that leaf, and the slots: check.py checks the whole line."""
import sys,subprocess
from pdlib import *
def cand(s):
    p=parse(s);K=kids(p);E=eds(p);out=[]
    for c in classes(p):
        l=c[0];q=p[l];k=1;x=q
        while len(K[x])==1 and x: k+=1;x=p[x]
        out.append((-k,canon([e for e in E if l not in e],q)))
    if len(K[0])==1:                                  # v itself a leaf
        out.append((-1,canon([e for e in E if 0 not in e],K[0][0])))
    seen=[];[seen.append(t) for _,t in sorted(out) if t not in seen];return seen
T=list(dict.fromkeys(l.split()[0] for l in open(sys.argv[1])));C={s:cand(s) for s in T};done={}
for i,sec in enumerate(sys.argv[2:]):
    j=0
    while True:
        batch=[(s,C[s][j]) for s in T if s not in done and j<len(C[s])]
        if not batch: break
        r=subprocess.run(['./beam',sec,str(100*i+j+1)],input='\n'.join(c for _,c in batch)+'\n',capture_output=True,text=True).stdout
        ok={l.split()[0]:l.split()[3:] for l in r.splitlines() if ' FOUND ' in l}
        for s,c in batch:
            if c in ok: done[s]=(j+1,c);print('('+c+')','0s','FOUND',0,*(len(c)//2-int(x) for x in ok[c]),flush=True)   # the leaf on slot 0, the rest mirrored
        j+=1
        if j>=8 and i+1<len(sys.argv)-2: break
    print(f'round {sec} s a leaf: {len(done)} of {len(T)} trees, first leaf tried was good for {sum(v[0]==1 for v in done.values())}',file=sys.stderr,flush=True)
