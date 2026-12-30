"""Checks beside BOUND.md. `python3 check_bound.py` (numpy, about 3 min, 4 threads at most).
tests: the lemma |eta|^2 <= 4kD; the one-parent inequality; the two averages; the numbers in the theorem.
size_bound.py measures where the counts first look Gaussian (BOUND.md section 7)."""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
from math import log, sqrt, pi, exp

def patterns_v(k, z):
    """v_z(y), y in Z_k: array k x 2k"""
    V = np.zeros((k, 2 * k))
    for y in range(k):
        V[y, y] += 1
        for zi in z:
            V[y, k + (y - zi) % k] += 1
    return V

# ---------- 1. the lemma ----------
def D_and_dist(k, d, th, slopes=True):
    al, be = th[:k], th[k:]
    y = np.arange(k)
    zs = np.indices((k,) * d).reshape(d, -1).T
    F = al[None, :] + sum(be[(y[None, :] - zs[:, i:i + 1]) % k] for i in range(d))
    D = 1 - np.mean(np.abs(np.exp(2j * pi * F).mean(1)) ** 2)
    # best element of H (grid over the two shifts, refined)
    best = 1e9
    for mu in (range(k) if slopes else [0]):
        tot = 0
        for r in (al + d * mu * y / k, be - mu * y / k):
            c = np.linspace(0, 1, 401)[:-1]
            c = np.concatenate([c, r % 1])
            dd = (r[:, None] - c[None, :]); dd -= np.round(dd)
            tot += (dd ** 2).mean(0).min()
        best = min(best, tot)
    return D, best

def lemma(rng):
    for d in (1, 2):
        for k in (2, 3, 4, 5, 7):
            worst = 0
            for start in range(12):
                th = rng.random(2 * k) if start % 2 else 0.1 * rng.standard_normal(2 * k)
                D, b = D_and_dist(k, d, th); r = b / max(D, 1e-12); step = 0.3
                for it in range(250):
                    t2 = th + step * rng.standard_normal(2 * k) * (rng.random(2 * k) < .4)
                    D2, b2 = D_and_dist(k, d, t2)
                    if D2 > 1e-7 and b2 / D2 > r:
                        th, r = t2, b2 / D2
                    else:
                        step = max(step * .98, .005)
                worst = max(worst, r)
            print(f"lemma  delta={d} k={k}: largest distance^2/D found {worst:.3f} (claimed <= 4)")
            assert worst <= 4

def control():
    k = 5; y = np.arange(k)
    D, b = D_and_dist(k, 1, np.concatenate([-y / k + 1e-3 * np.sin(y), y / k]), slopes=False)
    print(f"control (H without its slopes): distance^2/D = {b / D:.3g}, far above 4")
    assert b / D > 4

# ---------- 2. one parent's numbers give many leaves ----------
def fourier(rng):
    bad = 0; used = 0; least = 9
    for it in range(3000):
        k = int(rng.integers(2, 9)); q = int(rng.integers(k, 60 * k))
        z = rng.integers(0, k, q)
        mu = max(abs(np.exp(2j * pi * c * z / k).sum()) for c in range(1, k)) / q
        scale = 10 ** rng.uniform(-3, 0)
        al, be = scale * rng.random(k), scale * rng.random(k)
        if it % 2:  # near a character, where it is tight
            m = rng.integers(k); al = al * .1 - m * np.arange(k) / k; be = be * .1 + m * np.arange(k) / k
        y = np.arange(k)
        phi = np.abs(np.exp(2j * pi * (al[None] + be[(y[None] - y[:, None]) % k])).mean(1)) ** 2
        D = 1 - phi.mean()
        lhs = (1 - phi[z]).sum(); used += 1
        if D > 1e-9: least = min(least, lhs / (q * (1 - mu) * D) if mu < 1 else 9)
        bad += lhs < q * (1 - mu) * D - 1e-9
    print(f"one parent: {used} instances, {bad} failures; smallest ratio {least:.3f} (>= 1)")
    assert bad == 0

# ---------- 3. the averages of T^2 and Q ----------
def setup(k, pats):
    """whitened centred vectors Zt[u, y, :] on W, tilt 0; also the raw Gamma"""
    V = np.stack([patterns_v(k, z) for z in pats])
    Z = V - V.mean(1, keepdims=True)
    M = np.zeros((2 * k, 2 * k - 2))
    for b in range(2):
        Q = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :k - 1]]))[0][:, 1:]
        M[b * k:(b + 1) * k, b * (k - 1):(b + 1) * (k - 1)] = Q
    A = Z @ M
    G = np.einsum('uya,uyb->ab', A, A) / k
    w, U = np.linalg.eigh(G)
    return A @ (U / np.sqrt(w)) @ U.T, w

def averages(k, Zt):
    q = len(Zt); r = Zt.shape[2]
    T3 = np.zeros((r, r, r)); M = np.zeros(r); Es2 = 0; m22 = 0
    for i in range(0, q, 500):
        a = Zt[i:i + 500]; s = (a ** 2).sum(2)
        f = a.reshape(-1, r)
        for c in range(r):
            T3[c] += (f * f[:, c:c + 1]).T @ f / k
        M += np.einsum('uy,uya->a', s, a) / k; Es2 += (s ** 2).sum() / k
        C = np.einsum('uya,uyb->uab', a, a) / k
        m22 += (np.trace(C, axis1=1, axis2=2) ** 2 + 2 * (C ** 2).sum((1, 2))).sum()
    ET2 = (6 * (T3 ** 2).sum() + 9 * (M ** 2).sum()) / 36
    EQ = 3 * Es2
    ER4 = (3 * Es2 - 3 * m22) / 24
    smax = (Zt ** 2).sum(2).max()
    return ET2, EQ, ER4, smax

def moments(rng):
    for k, d, q in [(2, 1, 40), (3, 2, 90), (5, 1, 100), (5, 2, 200), (7, 2, 100)]:
        pats = rng.integers(0, k, (q, d))
        Zt, _ = setup(k, pats); r = 2 * k - 2
        ET2, EQ, ER4, s = averages(k, Zt)
        T = []; Qs = []
        for _ in range(20):
            w = rng.standard_normal((2000, r))
            X = np.einsum('uya,na->nuy', Zt, w)
            T.append((X ** 3).mean(2).sum(1) / -6); Qs.append((X ** 4).mean(2).sum(1))
        mT, mQ = np.mean(np.concatenate(T) ** 2), np.mean(np.concatenate(Qs))
        print(f"averages k={k} delta={d} q={q}: E T^2 {ET2:.4g} (sampled {mT:.4g}, bound {s*r/2:.4g}); "
              f"E Q {EQ:.4g} (sampled {mQ:.4g}, bound {3*s*r:.4g})")
        assert ET2 <= s * r / 2 and EQ <= 3 * s * r
        assert abs(mT - ET2) < .15 * ET2 + 1e-9 and abs(mQ / EQ - 1) < .05

# ---------- free nodes: at least n/18 ----------
def free(rng):
    worst = 9
    for it in range(1500):
        n = int(rng.integers(2, 600)); adj = [[] for _ in range(n)]
        p = rng.choice([.5, .9, .97, 1.0])
        for v in range(1, n):
            u = v - 1 if rng.random() < p else int(rng.integers(v))
            adj[u].append(v); adj[v].append(u)
        col = [0] * n; st = [(0, -1)]
        while st:
            v, par = st.pop()
            for w in adj[v]:
                if w != par: col[w] = 1 - col[v]; st.append((w, v))
        leaves = [v for v in range(n) if len(adj[v]) == 1]
        if len(leaves) >= n / 9:
            q = max(sum(col[v] == c for v in leaves) for c in (0, 1))
        else:
            good = {v for v in range(n) if len(adj[v]) == 2 and all(len(adj[w]) == 2 for w in adj[v])}
            q = 0
            for c in (0, 1):
                used = set(); got = 0
                for v in good:
                    nb = {v, *adj[v]}
                    if col[v] == c and not nb & used: used |= nb; got += 1
                q = max(q, got)
        worst = min(worst, q / n)
    print(f"free nodes: smallest q/n over 1500 trees {worst:.3f} (>= 1/18 = {1/18:.3f})")
    assert worst >= 1 / 18

# ---------- 4. the numbers ----------
def constants(C=1e7, verbose=True):
    ks = list(range(2, 3000)) + [10 ** e for e in range(4, 13)]
    for k in ks:
        L = log(16 * k); m = C * k * k * L; q = m / 18; n = m + 1; r = 2 * k - 2
        a = .25; g = exp(-2 * a) * q / (2 * k)
        D = sqrt(2 * 18.000001 * q) * (1 + sqrt(L)) + sqrt(2 * k)
        rho2 = 1 / (4 * pi * pi * 10); s = 10 / g; T = 3.3 * r + 30
        # failure of (C),(i),(ii)
        fail = 1 / (8 * k) + 4 * k * exp(-q / (16 * k)) + k * k * exp(-q / (8 * k * k))
        ok = [fail < 1 / k, D < g * a / (2 * sqrt(5)),                        # tilt
              (3 * s * r) <= 1 / 16, T * s <= 9 / 64]
        ET2 = s * r / 2; EQ = 3 * s * r
        # parts of the integral, as fractions of the integral of g
        P_out = r / (4 * pi * pi * g) / rho2 + EQ + exp(min(0, r / 2 * log(2) - T / 4))
        main = 1 - P_out - ET2 / 2 - exp(1 / 3) / 3 * EQ
        lost2 = exp(1 / 6 - 1 / (8 * sqrt(s))) + T / 6 * exp(-1 / (16 * sqrt(s)))
        lost3 = exp(r / 2 * log(3) - T / 6)
        e4 = (k - 1) * log(880 * pi * pi) - q * rho2 / (88 * k)
        lost4 = exp(min(e4, 50))
        ok.append(main - lost2 - lost3 - lost4 > 0)
        if not all(ok):
            if verbose: print(f"constants: C={C:g} fails at k={k}: {ok}")
            return False
    return True

if __name__ == "__main__":
    rng = np.random.default_rng(int(os.environ.get("SEED", 1)))
    if True:
        lemma(rng); control(); fourier(rng); moments(rng); free(rng)
        assert constants(1e7)
        print("constants: m >= 1e7 k^2 ln(16k) passes every inequality, k = 2..3000 and powers of ten to 1e12")
        print("control: 1e5 passes?", constants(1e5))
        for k in (2, 8, 9, 11):
            print(f"k={k}: {1e7*k*k*log(16*k):.3g} edges (old 1e24 k^4 = {1e24*k**4:.3g})")
        print("ALL PASSED")
