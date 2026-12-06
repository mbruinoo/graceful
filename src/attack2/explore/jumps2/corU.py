# Corollary U: interval support X with p1 >= 2 and (p1-1) + 2(p2-1) >= A + 3, A = sum_{j>=3} j q_j,
# (or the mirror statement) is a jump multiset: X = Y u Z with Y in Thm 21.12's class and Z in its mirror.
# Builds rho by concatenation and checks the jumps.  Usage: python3 corU.py Lmax n_random
import sys, random
from collections import Counter
sys.path.insert(0, '../jumps')
from theoremA import theorem_A, jumps

def thmA_any(X):
    """Theorem 21.12 or its mirror (via inverse permutation)."""
    if all(v >= -2 for v in X): return theorem_A(X)
    rho = theorem_A([-v for v in X]); D = len(rho) - 1
    inv = [0] * (D + 1)
    for x in range(1, D + 1): inv[rho[x]] = x
    return inv

def concat(r1, r2):
    a = len(r1) - 1
    return r1 + [v + a for v in r2[1:]]

def split_U(X):
    c = Counter(X); A = sum(j * c[-j] for j in range(3, 1 + max(-v for v in X)))
    p1, p2 = c[1], c[2]
    if p1 < 2 or (p1 - 1) + 2 * (p2 - 1) < A + 3 or c[-1] < 1 or c[-2] < 1: return None
    b = min(p2 - 1, (A + 3) // 2); a = A + 3 - 2 * b
    assert 0 <= a <= p1 - 1
    Z = [1] * a + [2] * b + [-1, -2] + [v for v in X if v <= -3]
    Y = list((Counter(X) - Counter(Z)).elements())
    return Y, Z

def corU(X):
    s = split_U(X)
    if s is None:
        s2 = split_U([-v for v in X])
        if s2 is None: return None
        Y, Z = [-v for v in s2[0]], [-v for v in s2[1]]
    else: Y, Z = s
    return concat(thmA_any(Y), thmA_any(Z))

def check(X):
    r = corU(X)
    if r is None: return None
    assert jumps(r) == sorted(X), X
    return True

if __name__ == "__main__":
    Lmax, nr = int(sys.argv[1]), int(sys.argv[2])
    import subprocess
    tot = cov = 0
    for line in subprocess.run(['python3', '../jumps/gen_is.py', '2', str(Lmax)], capture_output=True, text=True).stdout.split('\n'):
        if not line: continue
        X = list(map(int, line.split()))[1:]
        if max(X) <= 2 or -min(X) <= 2: continue          # Theorem 21.12 itself
        tot += 1
        if check(X): cov += 1
    print(f"exhaustive, sizes <= {Lmax}, min(M,m) >= 3: {cov}/{tot} covered by Corollary U, all outputs verified")
    random.seed(1); done = 0
    while done < nr:
        M, m = random.randint(3, 30), random.randint(3, 30)
        P = list(range(1, M + 1)) + [random.choice([1, 2]) for _ in range(random.randint(0, 600))]
        N = list(range(1, m + 1))
        s = sum(P) - sum(N)
        if s < 0: continue
        while s > 0:
            v = random.choice([1, 2]) if random.random() < 0.7 else random.randint(1, m)
            v = min(v, s); N.append(v); s -= v
        X = P + [-v for v in N]
        if random.random() < 0.5: X = [-v for v in X]
        if check(X): done += 1
    print(f"{nr} random covered cases verified (|X| up to ~{600+60})")
