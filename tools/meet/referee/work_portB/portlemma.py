"""Item 1a: port lemma and two-port lemma, brute force over every graceful line on m <= MMAX dots.
Usage: python3 portlemma.py MMAX WORDLEN"""
import sys, itertools
from common import *

def graceful_lines(m):
    """all graceful lines on m dots (vertices named by slot); each as (line, E)"""
    out = []
    def rec(d, par, E):
        if d == 0:
            out.append((list(range(m)), set(E))); return
        for a in range(0, m - d):
            b = a + d
            def f(v):
                while par[v] != v: v = par[v]
                return v
            ra, rb = f(a), f(b)
            if ra == rb: continue
            p2 = list(par); p2[ra] = rb
            E.append(frozenset((a, b))); rec(d - 1, p2, E); E.pop()
    rec(m - 1, list(range(m)), [])
    return out

def step(line, E, g, hub, newv):
    """insert leaf newv on hub at gap g; return new line and edge set"""
    return insert(line, g, newv), E | {frozenset((hub, newv))}

if __name__ == '__main__':
    MM, WL = int(sys.argv[1]), int(sys.argv[2])
    stats = dict(lines=0, ports=0, portlemma_fail=0, pairs=0, pairs_pos=0, words=0, word_fail=0, nonpos_pairs=0, nonpos_fail=0)
    for m in range(2, MM + 1):
        for line, E in graceful_lines(m):
            stats['lines'] += 1
            P_ = {h: [g for g in range(m + 1) if is_port(line, E, g, h)] for h in line}
            # port lemma: insert 3 leaves in a row, tracking the gap
            for h in line:
                for g in P_[h]:
                    stats['ports'] += 1
                    ln, Ed, gg, hh = line, E, g, h
                    for t in range(3):
                        v = ('n', t); hs = ln.index(hh)
                        ln, Ed = step(ln, Ed, gg, hh, v)
                        if not graceful(ln, Ed): stats['portlemma_fail'] += 1; break
                        gg = gg if gg <= hs else gg + 1
                        if not is_port(ln, Ed, gg, hh): stats['portlemma_fail'] += 1; break
            # two-port lemma
            for hA in line:
                for hB in line:
                    if hA == hB: continue
                    for gA in P_[hA]:
                        for gB in P_[hB]:
                            kA, kB = len(shadow(line, E, gA)), len(shadow(line, E, gB))
                            if kA == kB: continue
                            stats['pairs'] += 1
                            (gi, hi), (go, ho) = ((gA, line.index(hA)), (gB, line.index(hB))) if kA > kB else ((gB, line.index(hB)), (gA, line.index(hA)))
                            pos = (go < gi and ho >= gi and hi >= go)
                            # mirror image: reflect slots x -> m-1-x, gaps g -> m-g
                            mgo, mgi, mho, mhi = m - go, m - gi, m - 1 - ho, m - 1 - hi
                            pos = pos or (mgo < mgi and mho >= mgi and mhi >= mgo)
                            if pos: stats['pairs_pos'] += 1
                            else: stats['nonpos_pairs'] += 1
                            bad_any = False
                            for word in itertools.product('AB', repeat=WL):
                                ln, Ed, g = line, E, {'A': gA, 'B': gB}
                                cnt = 0; ok = True
                                for c in word:
                                    hub = hA if c == 'A' else hB
                                    other = 'B' if c == 'A' else 'A'
                                    hs = ln.index(hub); gc = g[c]
                                    ln, Ed = step(ln, Ed, gc, hub, (c, cnt)); cnt += 1
                                    if not graceful(ln, Ed): ok = False; break
                                    g[c] = gc if gc <= hs else gc + 1
                                    if g[other] > gc: g[other] += 1
                                    if not (is_port(ln, Ed, g['A'], hA) and is_port(ln, Ed, g['B'], hB)): ok = False; break
                                if pos:
                                    stats['words'] += 1
                                    if not ok:
                                        stats['word_fail'] += 1
                                        if stats['word_fail'] < 5: print('FAIL', line, sorted(tuple(sorted(e)) for e in E), hA, hB, gA, gB, word)
                                elif not ok: bad_any = True
                            if not pos and bad_any: stats['nonpos_fail'] += 1
        print(m, stats, flush=True)
