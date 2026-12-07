"""Exhaustive top-down search (own method, independent of CP-SAT/LP).
Each leg is an equation a + b = c: sum leg v + d = u (roles: c inner; a,b = outer and d in some order),
difference leg u + d = v (c outer, a = u inner, b = d < u).  Inner labels carry 1 role, outer labels carry
2 roles (outer and d).  Going down from the top, the type of each label and whether it is the c of an
equation are forced by the roles it already has; only the decomposition c = a + b is chosen.
usage: python3 exh.py m k [T]   (T: require split T)   -> prints SAT block or UNSAT"""
import sys
sys.dont_write_bytecode = True
sys.setrecursionlimit(10000)

def search(m, k, T=None):
    top = m + 2 * k
    inn = {z: 0 for z in range(m + 1, top + 1)}; out = dict(inn); dd = dict(inn)
    legs = []
    hi = (lambda z: z > T) if T is not None else None

    def free(z):            # no role at all yet
        return inn[z] == 0 and out[z] == 0 and dd[z] == 0

    def rec(z):
        if z == m:
            return True
        i0, o0, d0 = inn[z], out[z], dd[z]
        if i0:
            return (o0 == 0 and d0 == 0) and rec(z - 1)
        if o0 and d0:
            return rec(z - 1)
        if o0 and not d0:
            return False
        if d0:   # z outer, must be c of a difference leg: z = u + d, u > d, u fresh (inner), d gets d-role
            for u in range(z - m - 1, m, -1):
                d = z - u
                if d >= u: break
                if d <= m: continue
                if T is not None and hi(u) + hi(d) != hi(z): continue
                if not free(u): continue
                if inn[d] or dd[d]: continue
                inn[u] = 1; dd[d] = 1; out[z] = 1; legs.append((u, z))
                if rec(z - 1): return True
                inn[u] = 0; dd[d] = 0; out[z] = 0; legs.pop()
            return False
        # no role: z inner, c of a sum leg z = a + b, a outer-role, b d-role (a == b allowed)
        for a in range(m + 1, z - m):
            b = z - a
            if T is not None and hi(a) + hi(b) != hi(z): continue
            if inn[a] or out[a] or inn[b] or dd[b]: continue
            if a == b:
                pass
            out[a] = 1; dd[b] = 1; inn[z] = 1; legs.append((z, a))
            if rec(z - 1): return True
            out[a] = 0; dd[b] = 0; inn[z] = 0; legs.pop()
        return False

    return list(legs) if rec(top) else None

if __name__ == '__main__':
    m, k = int(sys.argv[1]), int(sys.argv[2]); T = int(sys.argv[3]) if len(sys.argv) > 3 else None
    r = search(m, k, T)
    print(m, k, T, 'UNSAT' if r is None else ('SAT', r))
