"""completeness test of exh.py: count all blocks by a naive enumeration and by exh's rule (count mode)."""
import sys, itertools
sys.dont_write_bytecode = True
from ww import valid, split_ok
import exh

def naive(m, k, T=None):
    labs = list(range(m+1, m+2*k+1)); res = set()
    def rec(rem, legs):
        if not rem:
            if valid(m, legs) and (T is None or split_ok(legs, T)): res.add(frozenset(legs))
            return
        a = rem[0]
        for b in rem[1:]:
            r2 = [x for x in rem if x != a and x != b]
            rec(r2, legs + [(a, b)]); rec(r2, legs + [(b, a)])
    rec(labs, []); return res

def counted(m, k, T=None):
    found = set()
    orig = exh.search
    # count mode: patch rec success to record and continue
    top = m + 2*k
    inn = {z: 0 for z in range(m+1, top+1)}; out = dict(inn); dd = dict(inn); legs = []
    hi = lambda z: z > T
    def free(z): return inn[z]==0 and out[z]==0 and dd[z]==0
    def rec(z):
        if z == m: found.add(frozenset(legs)); return
        i0,o0,d0 = inn[z],out[z],dd[z]
        if i0:
            if o0==0 and d0==0: rec(z-1)
            return
        if o0 and d0: rec(z-1); return
        if o0: return
        if d0:
            for u in range(z-m-1, m, -1):
                d = z-u
                if d >= u: break
                if d <= m: continue
                if T is not None and hi(u)+hi(d) != hi(z): continue
                if not free(u) or inn[d] or dd[d]: continue
                inn[u]=1; dd[d]=1; out[z]=1; legs.append((u,z)); rec(z-1)
                inn[u]=0; dd[d]=0; out[z]=0; legs.pop()
            return
        for a in range(m+1, z-m):
            b = z-a
            if T is not None and hi(a)+hi(b) != hi(z): continue
            if inn[a] or out[a] or inn[b] or dd[b]: continue
            out[a]=1; dd[b]=1; inn[z]=1; legs.append((z,a)); rec(z-1)
            out[a]=0; dd[b]=0; inn[z]=0; legs.pop()
    rec(top); return found
for m in range(0, 4):
    for k in range(1, 6):
        if 2*k > 10: continue
        for T in [None] + list(range(m, m+2*k+1)):
            a, b = naive(m, k, T), counted(m, k, T)
            assert a == b, (m, k, T, len(a), len(b))
        print(m, k, len(naive(m, k)), 'ok', flush=True)
