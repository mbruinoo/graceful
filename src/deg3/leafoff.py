"""Slot form of 'every leaf comes off': for each branch, each slot its root reaches, and each leaf other than the
root, is there a line with the root on that slot from which that leaf comes off alone?  (Twin leaves on one
node count as one.)  Input: lines.cpp output with the leaf masks."""
import sys,collections
sys.path.insert(0,'.')
from brk import parse
def run(fn):
    tot=full=0; pairs=hit=0; worst=[]; bykind=collections.Counter(); bykindhit=collections.Counter()
    for L in open(fn):
        p=L.split()
        if len(p)<3: continue
        nm=p[0]; f=int(p[1]); par,dep=parse(nm); n=len(par)
        ch=collections.defaultdict(list)
        for v in range(1,n): ch[par[v]].append(v)
        leaves=[v for v in range(1,n) if not ch[v]]
        groups=collections.defaultdict(list)
        for l in leaves: groups[par[l]].append(l)
        for tok in p[2:]:
            if tok.startswith('nodes='): continue
            t,c,fe,lo=tok.split(':'); t=int(t)
            if int(c)==0 or t>f-1-t: continue
            m=int(lo,16); tot+=1; ok=True
            for u,G in groups.items():
                pairs+=1
                kind='leaf on the root' if u==0 else ('leaf beside another leaf' if len(G)==2 else ('only child' if len(ch[u])==1 else 'leaf beside a branch'))
                bykind[kind]+=1
                if any(m>>l&1 for l in G): hit+=1; bykindhit[kind]+=1
                else: ok=False
            full+=ok
    print(fn.split('/')[-1],'(branch, slot) pairs',tot,'every leaf comes off: %.2f%%'%(100*full/tot),'| (branch, slot, leaf): %.2f%%'%(100*hit/pairs),
          '|', ', '.join('%s %.1f%%'%(k,100*bykindhit[k]/bykind[k]) for k in sorted(bykind)))
for fn in sys.argv[1:]: run(fn)
