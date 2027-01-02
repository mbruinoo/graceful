#!/usr/bin/env python3
"""notes/zero_one_pile_rest.md, bare ways of every length: an opening of a short bare way is stretched at a clean cut (a way edge with every longer
edge on one side) by m more low nodes and m more top nodes, and the stretched labelling is carried out with real numbers and tested from the edges.
For each list at v: all N mod 12 and all m mod 12 (m = r + 12, so the ways are long).   The word may also have
one node with branches, next to p (c0..0) or next to v (0..0c).   usage: stretch.py path_to_openings path_to_closeup L,L,.. lists|all [c0|0c]"""
import sys, time, collections
import words
from words import XS, tree, Openings, finish, Ask, Closeup
def parse(par,W,v,s):
    t=s.split(); n=len(par); near=[]; 
    for i in range(1,n):
        a,b=t[i],t[par[i]]
        if 'M' in (a,b) or (a[0]=='T')==(b[0]=='T'): continue
        T_,L_=(i,par[i]) if a[0]=='T' else (par[i],i); near.append((int(t[L_]),int(t[T_][1:]),L_,T_))
    return t,near
def places(par,W,v,s,ks):
    """for each way edge k in ks (q_k,q_k+1): dict top -> (i,j) shift, or none"""
    t,near=parse(par,W,v,s); o=-min(int(x) for x in t if x[0] not in 'TM'); res=[]
    tops={int(x[1:]):i for i,x in enumerate(t) if x[0]=='T'}; lens={x+c:(x,c,a,b) for x,c,a,b in near}
    for k in ks:
        ee=[f for f in near if {f[2],f[3]}=={W[k],W[k+1]}]
        if not ee or ee[0][0]>0: continue
        x,c,nl,nt=ee[0]; l=x+c
        if not all(j in lens for j in range(l)) or not all(j in tops for j in range(o,c+1)): continue
        if any(f[0]>x or f[1]>c for f in near if f[0]+f[1]<l): continue
        up=lambda u:[f for f in near if f[0]+f[1]<l and u in f[2:]]; dn=lambda u:[f for f in near if f[0]+f[1]>l and u in f[2:]]
        # one end goes with the upper part, the other with the lower part; an edge from an upper low to a lower top crosses
        for lowup in (True,False):
            if lowup and up(nt) or (not lowup and up(nl)): continue
            if not lowup and dn(nt): continue
            # lowup: nl upper (its later edges cross), nt lower.  else: nt upper, nl lower
            islow=lambda u,val: val<x or (val==x and lowup)
            isup=lambda u,cc: cc<c or (cc==c and not lowup)
            # small positive or low numbers below x must not be joined to small numbers by a short edge if they shift
            bad=False
            for i in range(1,len(par)):
                a,b=t[i],t[par[i]]
                if a[0] in 'TM' or b[0] in 'TM': continue
                if islow(i,int(a)) or islow(par[i],int(b)): bad=True
            if bad: continue
            sh={}   # shift of values below: (i,j) meaning al*i+be*j ; value c itself (lower copy) and everything lower
            pend=[]; val={}
            # lengths of lower edges that do not cross: same shift as the top; crossing: top shift - (1,0)
            rel=[]
            for f in near:
                if f[0]+f[1]<=l: continue
                rel.append((f[1],f[0]+f[1],islow(f[2],f[0])))
            # base: values from c downwards to l are demanded; the top c (lower copy) and lengths just below the strip have shift (1,1)
            val={}
            # lengths >= N-o+1.. between: all values < = l done. lengths with index in (l, ...) up to where chain: seed
            import collections
            adj=collections.defaultdict(list); nodes=set()
            for top,le,cr in rel:
                d=1 if cr else 0; adj[top].append((le,-d)); adj[le].append((top,d)); nodes|={top,le}
            for cc in tops:
                if not isup(tops[cc],cc): nodes.add(cc)
            seeds=[u for u in nodes if u<=max(c,l+1)]
            # all values between c and l+1 : (1,1)
            ok=True; st=[]
            for u in seeds: val[u]=1; st.append(u)
            while st and ok:
                u=st.pop()
                for w,d in adj[u]:
                    if w in val:
                        if val[w]!=val[u]+d: ok=False
                    else: val[w]=val[u]+d; st.append(w)
            if not ok or any(u not in val for u in nodes):
                # a component that is not tied: take the largest shift that is there (it lies below everything tied)?
                if not ok: continue
                free=[u for u in nodes if u not in val]; mx=max(val.values(),default=1)
                comp=True
                # untied part: give shift mx if this keeps the order
                while free and ok:
                    u=free[0]; val[u]=mx; st=[u]
                    while st:
                        u=st.pop()
                        for w,d in adj[u]:
                            if w in val:
                                if val[w]!=val[u]+d: ok=False
                            else: val[w]=val[u]+d; st.append(w)
                    free=[u for u in nodes if u not in val]
                if not ok: continue
            vs=sorted(val.items())
            if any(a[1]>b[1] for a,b in zip(vs,vs[1:])) or min(val.values(),default=1)<1: continue
            sh={}
            for cc,i in tops.items(): sh[cc]=(1,0) if isup(i,cc) else (val[cc],1)
            res.append((k,lowup,sh))
    return res

def stretched(k0, W, t, place, m, word, X):
    """the tree with 2m more bare way nodes on the edge q_k q_k+1, and its numbers in the form of an opening"""
    e, lowup, sh = place; L = len(W)-1; x, c = None, None
    nl, nt = (W[e], W[e+1]) if t[W[e]][0] != 'T' else (W[e+1], W[e]); x = int(t[nl]); c = int(t[nt][1:])
    k, way = tree(word[:e]+'0'*(2*m)+word[e:], X); new = {}
    def num(u):
        a = t[u]
        if a == 'M': return 'M'
        if a[0] == 'T': i, j = sh[int(a[1:])]; return 'T%d' % (int(a[1:])+i*m+j*m)
        a = int(a); return str(a-m if a < x or (a == x and lowup) else a)
    for i in range(L+1): new[way[i if i <= e else i+2*m]] = num(W[i])
    st = [(-(-x+m-1)+i, c+m+i) if lowup else (x-m+i, c+m+1+i) for i in range(m)]; seq = []
    for lo, hi in st: seq += [f'T{hi}', str(lo)] if lowup else [str(lo), f'T{hi}']
    if (nl == W[e]) != lowup: seq.reverse()                    # the strip starts at its longest edge, on the upper side
    for i, a in enumerate(seq): new[way[e+1+i]] = a
    st = [(way[i if i <= e else i+2*m], W[i], int(0 < i < L)) for i in range(1, L+1)]      # off the way: same numbers as before, moved
    for u, w, z in st:
        for a, b in zip(k[u][z:], k0[w][z:]): new[a] = num(b); st.append((a, b, 0))
    return k, way, [new[i] for i in range(len(k))]
if __name__ == '__main__':
    op = Openings(sys.argv[1]); C = Closeup(sys.argv[2]); ask = Ask(sys.argv[2]); Ls = list(map(int, sys.argv[3].split(',')))
    LX = list(XS()) if sys.argv[4] == 'all' else sys.argv[4].split(','); form = sys.argv[5] if len(sys.argv) > 5 else '00'; total = bad = 0
    for word0 in ([form] if form == '00' else [form.replace('c', c) for c in 'lLESP2']):
        for X in LX:
            todo = None
            for L in Ls:
                word = word0[0]+'0'*(L-3)+word0[1]; cuts = range(word0[0] != '0', L-(word0[1] != '0')); k, W = tree(word, X); seen = collections.defaultdict(set); t0 = time.time()
                todo = {(r, m) for r in range(12) for m in range(24)}; total += 288
                for O, c, S, cap in [(4, 10, 4, 2000), (4, 12, 4, 8000), (5, 13, 4, 20000)]:
                    T, par = op(k, W, O, c, S, cap)
                    for t in T:
                        for pl in places(par, W, W[-1], ' '.join(t), cuts):
                            for r, m in sorted(todo):
                                k2, w2, t2 = stretched(k, W, t, pl, m, word, X); p2 = [0]*len(k2)
                                for u, cc in enumerate(k2):
                                    for w in cc: p2[w] = u
                                if finish(k2, w2, p2, t2, 1200000+r, C, ask, seen[r, m]): todo.discard((r, m))
                        if not todo or time.time()-t0 > 25: break
                    if not todo or time.time()-t0 > 25: break
                bad += len(todo)
                if todo: print('  left', word0, X, f'L = {L}+2m', len(todo), sorted(todo)[:6], flush=True)
        print(f'word {word0[0]}0..0{word0[1]}, L in {Ls} + 2m, m = 0..23: cases so far {total}, left {bad}', flush=True)
