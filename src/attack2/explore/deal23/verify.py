# (c) Build every deal-reachable size vector as an actual placement (deal at the base's seam)
# and test it against the tree definition with lib23.check.  Exhaustive small ranges,
# then random size vectors for large J (assignment by random search for the sum condition).
import sys, random
from lib23 import base, m1_base, seams, deal, check
from reach import reach, multisets
from jump import is_jump

def bases_full(J):
    st, M0, p, tau = base(J); out = [(st, M0, p, tau)]
    if J % 4 == 3 and J >= 7:
        s1 = m1_base(J); p1, t1, _ = seams(s1)[0]; out.append((s1, 1, p1, t1))
    return out

def build(J, st, M0, p, tau, asg):
    """asg[i] = target size of stem i (stems in the order of st)."""
    c = p - tau
    d = [a - M0 for a in asg]
    X = [st[i][1] - c for i in range(J) for _ in range(d[i])]
    ok, rho = is_jump(X, True)
    if not ok: return None
    return deal(st, p, tau, d, rho)

def exhaustive(J, lo, H):
    n = bad = 0
    B = bases_full(J)
    for sz in multisets(J, lo, H):
        for st, M0, p, tau in B:
            S = [s[1] - (p - tau) for s in st]
            a = reach(S, M0, sz)
            if a:
                P = build(J, st, M0, p, tau, a); n += 1
                r = check(P, sz)
                if r: bad += 1; print("FAIL", J, sz, r)
                break
    return n, bad

def random_run(J, trials, H, seed):
    rnd = random.Random(seed); n = bad = nosum = nojump = 0
    st, M0, p, tau = base(J); c = p - tau; S = [s[1] - c for s in st]
    for _ in range(trials):
        sz = [rnd.randint(M0, H) for _ in range(J)]
        # local search for an assignment with sum_t t*(M-M0) = 0
        a = sz[:]; rnd.shuffle(a)
        f = lambda a: sum(t * (x - M0) for t, x in zip(S, a))
        for it in range(20000):
            v = f(a)
            if v == 0: break
            i, j = rnd.randrange(J), rnd.randrange(J)
            b = a[:]; b[i], b[j] = b[j], b[i]
            if abs(f(b)) <= abs(v) or rnd.random() < 0.05: a = b
        if f(a) != 0: nosum += 1; continue
        P = build(J, st, M0, p, tau, a)
        if P is None: nojump += 1; continue
        n += 1
        r = check(P, sz)
        if r: bad += 1; print("FAIL", J, sz, r)
    return n, bad, nosum, nojump

if __name__ == "__main__":
    tot = totbad = 0
    for J, lo, H in [(3,1,8),(4,1,7),(5,1,6),(6,1,5),(7,1,5),(8,1,4),(9,1,4),(10,2,6),(11,1,4),(12,1,3),(13,1,3),(14,2,4),(15,1,3)]:
        n, b = exhaustive(J, lo, H); tot += n; totbad += b
        print("exhaustive J", J, "sizes", lo, H, "built+checked", n, "failures", b, flush=True)
    print("EXHAUSTIVE TOTAL", tot, "failures", totbad)
    rt = rb = 0
    for J in range(16, 31):
        n, b, ns, nj = random_run(J, 10, 4, J)
        rt += n; rb += b
        print("random J", J, "built", n, "fail", b, "no sum-zero assignment found", ns, "assignment not jump", nj, flush=True)
    print("RANDOM TOTAL", rt, "failures", rb)
