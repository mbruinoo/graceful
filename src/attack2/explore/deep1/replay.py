"""replay.py: parse lfind/lfmu output lines, replay each witness, yield the sequence of (lo, move) pairs."""
import re, sys
import pl

def parse(line):
    m = re.search(r'start=[^:]*:(\S+) map=\S+ steps=(\S+)', line)
    if not m: return None
    st = m.group(1).split(',')
    E = [tuple(map(int, e.split('-'))) for e in st]
    M = len(E); lo = pl.to_lo(E, M)
    steps = []
    for s in m.group(2).split(','):
        k, g, es = s.split(':')
        if '/' in g: g1, g2 = map(int, g.split('/'))
        else: g1, g2 = int(g), None
        ee = [tuple(map(int, e.split('-'))) for e in es.split(';')]
        steps.append((k, g1, g2, ee))
    return lo, steps

def run(line):
    p = parse(line)
    if p is None: return None
    lo, steps = p
    out = []
    for k, g1, g2, ee in steps:
        m = len(lo) - 1
        if k == 'L':
            sh = lambda z: z + (z >= g1); np = 1
        else:
            sh = lambda z: z + (z >= g1) + (z >= g2); np = 2
        E = [(sh(a), sh(b)) for a, b in pl.edges(lo)] + ee
        assert pl.is_graceful(E, m + np), (line[:30], k, g1, g2)
        out.append((lo, (k, g1, g2, ee)))
        lo = pl.to_lo(E, m + np)
    out.append((lo, None))
    return out
