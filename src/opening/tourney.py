# tourney.py RFILE...: candidate opening properties, each tested both ways on restrict-output files (R rows + T lines,
# trees in increasing n): "Q => live" is killed by a dead line with Q, "live => Q" by a live line without Q.
# Prints, for each candidate and direction, the number of counterexamples and the smallest one (fewest tree dots, then
# fewest line dots).  Also hypothesis (iv): every anchor lies on a live start edge.
import sys
from collections import defaultdict
from feat import TreeInfo, demands, t2slots
sys.path.insert(0, '.')

def trees(paths):
    for path in paths:
        cur = None
        for ln in open(path):
            p = ln.split()
            if p[0] == 'T':
                if cur: yield cur
                n = int(p[2]); adj = [[] for _ in range(n)]; i = 3
                while '-' in p[i]: a, b = map(int, p[i].split('-')); adj[a].append(b); adj[b].append(a); i += 1
                anch = set(map(int, p[p.index('anchors') + 1:])) if 'anchors' in p else None
                cur = (p[1], n, adj, anch, [])
            elif p[0] == 'R':
                line = tuple(map(int, p[4].split(','))); fl = dict(zip(p[5::2], map(int, p[6::2])))
                cur[4].append((line, int(p[3]), fl))
        if cur: yield cur

def main():
    from mine_lib import features
    smax = 8
    kill = {}; cnt = defaultdict(int); anchfail = []; nonanch_dead = 0
    for tag, n, adj, anch, rows in trees(sys.argv[1:]):
        ti = TreeInfo(adj); edges_live = defaultdict(bool)
        def canon(c, par):
            return '(' + ''.join(sorted(canon(y, c) for y in adj[c] if y != par)) + ')'
        ekey = {}
        for a in range(n):
            for b in adj[a]: ekey[(a, b)] = tuple(sorted((canon(a, b), canon(b, a))))
        for line, live, fl in rows:
            s = len(line)
            if s == 2:
                edges_live[ekey[(line[0], line[1])]] |= bool(live)
            F = features(line, ti); F.update({'restr_' + k: bool(v) for k, v in fl.items()})
            for q, v in F.items():
                if v is None: continue
                for dirn, bad in (('Q=>live', v and not live), ('live=>Q', live and not v)):
                    if bad:
                        cnt[(q, dirn)] += 1
                        if (q, dirn) not in kill: kill[(q, dirn)] = (n, s, tag, ' '.join(f"{a}-{b}" for a in range(n) for b in adj[a] if a < b), line)
                    else: cnt[(q, dirn, 'ok')] += 0
        if anch is not None:
            for v in sorted(anch):
                if not any(edges_live[ekey[(v, w)]] for w in adj[v]): anchfail.append((n, tag, v))
            for v in range(n):
                if v not in anch and not any(edges_live[ekey[(v, w)]] for w in adj[v]): nonanch_dead += 1
    qs = sorted({k[0] for k in kill} | {k[0] for k in cnt})
    for q in qs:
        for d in ('Q=>live', 'live=>Q'):
            k = kill.get((q, d))
            print(f"{q:22s} {d:8s} counterexamples {cnt[(q, d)]:8d}  " + (f"smallest n={k[0]} s={k[1]} tree [{k[3]}] line {','.join(map(str, k[4]))}" if k else "none"))
    print("(iv) anchors without a live start edge:", len(anchfail), anchfail[:5], "; non-anchors without one:", nonanch_dead)
main()
