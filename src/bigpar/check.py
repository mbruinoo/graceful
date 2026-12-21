# check.py FILE...: separate check of the certificate files written by par.cpp (OUTF). Shares no code with the search.
# Row: "FOUND|BEST id v | edges | line (vertex by slot) | ALL : removals | w y z : removals | ...". A removal is "x" or "x+y" (a two-leaf move).
# Checks: the line is graceful with v on slot 0 and is all of T; every removal takes off leaves only, never v, and leaves a graceful line down to one edge (so the
# line can be built in class A); a two-leaf removal hangs on two old dots; for every w the first removal is y (or the true pair y, z), and y is a leaf on w;
# With --orb (files made with ORB=1): one dot of every class under the symmetries of (T, v) is enough.
# FOUND rows serve every leaf-carrying dot other than v.
import sys
def graceful(o, E):
    pos = {x: i for i, x in enumerate(o)}; return sorted(abs(pos[a] - pos[b]) for a, b in E) == list(range(1, len(o)))
def cut(o, E, S): return [x for x in o if x not in S], [e for e in E if e[0] not in S and e[1] not in S]
def leaf(E, x): return sum(x in e for e in E) == 1
def chain(o, E, steps, v):
    if not graceful(o, E): return False
    for S in steps:
        if v in S or any(not leaf(E, x) for x in S): return False
        o, E = cut(o, E, S)
        if o[0] != v or len(E) != len(o) - 1 or not graceful(o, E): return False
    return len(o) == 2
def orbits(v, E):   # dot -> name of its class under the symmetries of (T, v): the bracket strings of the subtrees on the way down from v
    A = {}
    for a, b in E: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    f = lambda x, p: '(' + ''.join(sorted(f(y, x) for y in A[x] if y != p)) + ')'
    out = {}
    def walk(x, p, s): out[x] = s + '/' + f(x, p); [walk(y, x, out[x]) for y in A[x] if y != p]
    walk(v, -1, ''); return out
if __name__ == '__main__':
  good = bad = served = total = 0; found = 0
  for f in [a for a in sys.argv[1:] if a != '--orb']:
      for l in open(f):
          p = [q.split() for q in l.split('|')]; tag, i, v = p[0][0], p[0][1], int(p[0][2]); E = [tuple(map(int, e.split('-'))) for e in p[1]]; o = [int(x) for x in p[2]]
          rd = lambda q: [tuple(map(int, s.split('+'))) for s in q]
          ok = o[0] == v and sorted(o) == list(range(len(E) + 1)) and chain(o, E, rd(p[3][2:]), v)
          ORB = {}
          if '--orb' in sys.argv: ORB = orbits(v, E)
          need = {a if leaf(E, b) else b for a, b in E if (leaf(E, a) or leaf(E, b))} - {v}; need = {ORB.get(w, w) for w in need}; have = set()
          for q in p[4:]:
              w, y, z = map(int, q[:3]); S = (y,) if z < 0 else (y, z); have.add(ORB.get(w, w))
              ok &= leaf(E, y) and any(set(e) == {w, y} for e in E)
              if z >= 0: ok &= leaf(E, z) and not graceful(*cut(o, E, (y,))) and not graceful(*cut(o, E, (z,)))
              o2, E2 = cut(o, E, S); ok &= chain(o2, E2, rd(q[4:]), v)
          ok &= have <= need and (tag != 'FOUND' or have == need); found += tag == 'FOUND'
          good += ok; bad += not ok; served += len(have); total += len(need)
          if not ok: print('BAD', f, i)
  print('rows checked', good, 'bad', bad, '; par-universal lines', found, '; dots served', served, 'of', total)
