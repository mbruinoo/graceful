#!/usr/bin/env python3
"""Small rests, v at distance >= 2 from p: every tree with n nodes off the pile (p and v among them), v no leaf and with a child that is no leaf
(other leaves of v: leaf peel), N = 16000080 + r for r = 0..11.  First the opening bottom/top of the page, then a search over few numbers near the
ends; the middle is filled by closeup (src/glue/zero_finish/closeup.cpp).  Every answer is tested from the edges alone (far.test).
usage: small.py n path_to_closeup [all]   (all: also v with only leaves besides the way)"""
import sys, random, subprocess, networkx as nx
from far import test
rnd = random.Random(1)
class Closeup:
    def __init__(s, exe, bud=3000, low=80): s.p = subprocess.Popen([exe, '0', str(bud), str(low)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1); s.memo = {}
    def ask(s, l):
        if l not in s.memo: s.p.stdin.write(l+'\n'); s.p.stdin.flush(); s.memo[l] = s.p.stdout.readline().strip()
        return s.memo[l]
def rooted(n):
    for g in nx.nonisomorphic_trees(n):
        seen = set()
        for p in g:
            for v in g:
                if nx.shortest_path_length(g, p, v) < 2: continue
                def f(u, q): return '('+''.join(sorted(f(w, u) for w in g[u] if w != q))+('v' if u == v else '')+')'
                k = f(p, None)
                if k not in seen: seen.add(k); yield g, p, v, k
def fill(C, num, par, order, N):
    """num: given numbers; returns all numbers or None. What the ends owe: numbers without a length, lengths without a number"""
    n = len(order); o = -min(num.values()); near = lambda x: x > N-60
    deb = [x for x in num.values() if x > 0]+list(range(N-o+1, N+1)); E = [(abs(num[a]-num[b]), a, b) for b, a in par.items() if a in num and b in num]
    if {-x for x in num.values() if x < 0} != set(range(1, o+1)) or len({e[0] for e in E}) < len(E): return None
    if sorted(filter(near, deb)) != sorted(e[0] for e in E if near(e[0])): return None
    deb = [x for x in deb if not near(x)]; E = [e for e in E if not near(e[0])]
    for e in list(E):
        if e[0] in deb: deb.remove(e[0]); E.remove(e)
    gen = [u for u in order if u not in num]
    if len(deb) != len(E) or len(gen) > 8: return None
    if not gen: return dict(num) if not deb else None
    fx = sorted(set(num.values())); fi = {x: -(i+1) for i, x in enumerate(fx)}; gi = {u: i for i, u in enumerate(gen)}
    pr = [gi[par[u]] if par[u] in gi else fi[num[par[u]]] for u in gen]
    l = f"{N} {len(fx)} {' '.join(map(str, fx))} {len(gen)} {' '.join(map(str, pr))} {len(E)} "+' '.join(f"{fi[num[a]]} {fi[num[b]]} {c}" for (_, a, b), c in zip(E, deb))
    r = C.ask(l)
    if r[:1] != '1': return None
    d = dict(num); d.update(zip(gen, map(int, r.split(';')[1].split()))); return d
def zigzag(g, way, par, N):
    L = len(way)-1; low = [way[0]]; top = []; hold = 0
    for j in range(1, L+1):
        q = way[j]; br = [w for w in g[q] if w not in way]; rnd.shuffle(br)
        if j % 2: top.append(q); low += [w for w in br if g.degree(w) == 1 and rnd.random() < .3]
        else:
            low.append(q)
            for w in br:
                if not hold and rnd.random() < .25: hold = 1
                else: top.append(w)
    o = len(low)-1; num = {x: -i for i, x in enumerate(low)}; num.update({x: N-o-len(top)+1+i for i, x in enumerate(top)})
    return num
def ends(C,order,par,p,v,N,good,maxo=3,maxt=6,maxs=3,cap=6000):
    """descending: numbers N-o-j (tops), -i, small; grow by deciding who pays each length/number near N"""
    for o in range(1,maxo+1):
        for V in (-o,N-o):
            lows=[-i for i in range(1,o+1) if -i!=V]; tops=[N-o-j for j in range(maxt) if N-o-j!=V]
            vals=lows+tops+list(range(1,maxs+1)); out=[]
            ch={}
            for b,a in par.items(): ch.setdefault(a,[]).append(b)
            def near(x): return x>N-60
            bfs = order
            def rec(i,num,used,lens,nl):
                if len(out)>=cap*4: return
                if i==len(bfs):
                    if nl>0: return
                    nb=sorted(x for x in list(num.values())+list(range(N-o+1,N+1)) if near(x)); 
                    if nb==sorted(x for x in lens if near(x)): out.append(dict(num))
                    return
                u=bfs[i]; op=[None]+vals; rnd.shuffle(op)
                if nl>len(bfs)-i: return
                for x in op:
                    if x is None: rec(i+1,num,used,lens,nl); continue
                    if x in used: continue
                    L=[]
                    for w in [par[u]]+ch.get(u,[]):
                        if w in num: L.append(abs(num[w]-x))
                    if len(set(L))<len(L) or any(l in lens for l in L): continue
                    num[u]=x; rec(i+1,num,used|{x},lens|set(L),nl-(x<0)); del num[u]
            rec(0,{p:0,v:V},{0,V},set(),len(lows)); rnd.shuffle(out)
            for num in out[:cap]:
                d=fill(C,num,par,order,N)
                if d and good(d): return d
if __name__ == '__main__':
    n = int(sys.argv[1]); C = Closeup(sys.argv[2]); tot = z = e = 0; left = []
    for g, p, v, k in rooted(n):
        way = nx.shortest_path(g, p, v)
        if g.degree(v) == 1 or (len(sys.argv) < 4 and all(g.degree(w) == 1 or w in way for w in g[v])): continue
        par = {}; bfs = [p]
        for u in bfs:
            for w in g[u]:
                if w != par.get(u): par[w] = u; bfs.append(w)
        kids = [[w for w in g[u] if par.get(w) == u] for u in range(n)]; order = [u for u in bfs if u not in (p, v)]
        for r in range(12):
            N = 16000080+r; tot += 1; good = lambda d: test(kids, d, way, N); d = None
            for _ in range(40):
                num = zigzag(g, way, par, N); d = fill(C, num, par, order, N)
                if d and good(d): z += 1; break
                d = None
            if d: continue
            for a in ((2, 5, 3), (3, 6, 2), (3, 5, 4)):
                d = ends(C, order, par, p, v, N, good, *a)
                if d: break
            if d: e += 1
            else: left.append((k, r))
    print(f'n = {n}: cases {tot}, by the opening {z}, by a search at the ends {e}, left {len(left)}', left[:20], flush=True)
