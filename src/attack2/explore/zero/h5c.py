# H5 as one closed class.  G = placements (label 0 at the left) obtained from a single bracket by undoing:
#   (leaf)   a leaf other than the 0 vertex was added last (Lemma IC), remainder in G
#   (branch) a whole branch at the 0 vertex was added last (0 vertex has >= 2 neighbours), remainder in G
#   (peel)   the 0 vertex is a leaf: delete it, close the gap, flip left-right; remainder in G
# Question: does every (T,v) that carries 0 in some graceful labelling carry 0 in a placement of G?
# Variants: G_lb = all three; G_b = branch+peel only; G_l = leaf+peel only.
import sys
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import defaultdict,Counter
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
def comp(adj,w,v):
    S={w}; st=[w]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y!=v and y not in S: S.add(y); st.append(y)
    return S
def flip(q):
    m=len(q); return tuple(m-(p+i+1) for i,p in enumerate(q))
G={k:{(0,)} for k in ('lb','b','l','c')}
for m in range(2,M+1):
    new={k:[] for k in G}; has=defaultdict(set); kind={}
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        ok={k:False for k in G}
        if len(adj[0])==1:
            q=remove(pos,{0})
            if q:
                fq=flip(q)
                for k in G: ok[k]=fq in G[k]
        else:
            for w in adj[0]:
                S=comp(adj,w,0); q=remove(pos,S)
                if q:
                    for k in ('lb','b'): ok[k]=ok[k] or q in G[k]
                    if max(S)-min(S)+1==len(S): ok['c']=ok['c'] or q in G['c']
        for a in range(1,m+1):
            if len(adj[a])==1:
                q=remove(pos,{a})
                if q:
                    for k in ('lb','l','c'): ok[k]=ok[k] or q in G[k]
        for k in G:
            if ok[k]: new[k].append(pos)
        o=(min(ahu(adj,x) for x in range(m+1)),ahu(adj,0))
        kind[o]='leaf' if len(adj[0])==1 else ('deg2' if len(adj[0])==2 else 'deg>=3')
        has[o]|={k for k in G if ok[k]}
    for k in G: G[k].update(new[k])
    c=Counter((kind[o],k) for o in has for k in has[o]); tot=Counter(kind.values())
    print('n=%d'%(m+1),' | '.join('%s: %d pairs, all three %d, with the branch on consecutive labels %d'%(kd,tot[kd],c[(kd,'lb')],c[(kd,'c')]) for kd in ('leaf','deg2','deg>=3') if tot[kd]),flush=True)
    for o in has:
        if 'c' not in has[o]: print('     not with consecutive-label branches:',kind[o],o[1])
