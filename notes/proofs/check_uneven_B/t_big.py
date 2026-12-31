import sys, random, math, time
import check as C
def loads(kind, N, m, r):
    out = []
    for i in range(N):
        q = r.randint(m, 2*m)
        if kind == 'two':   h = [r.randint(4, 7) for _ in range(q)]+[r.randint(16, 31) for _ in range(r.randint(m, 2*m))]+[0]*r.randint(0, m)
        elif kind == 'one': h = [r.randint(2, 3) for _ in range(q)]
        elif kind == 'const': h = [5]*q                                    # rank 1
        elif kind == 'near': h = [5]*q+([4] if i % 9 == 0 else [])         # nearly rank 1
        elif kind == 'rare': h = [1]*q+([40]*r.randint(1, 3) if i % 6 == 0 else [])
        elif kind == 'power': h = [int(r.random()**-.8) for _ in range(int(m*r.random()**-.5))]
        elif kind == 'split': h = ([3]*q if i % 2 else [r.randint(8, 15) for _ in range(q)])
        elif kind == 'giant': h = [r.randint(2, 7) for _ in range(q)]+([5000] if i == 0 else [])+([3]*3000 if i == 1 else [])
        out.append(h)
    return out
if __name__ == "__main__":
    part = int(sys.argv[1]); r = random.Random(part); t0 = time.time(); lim = float(sys.argv[2]); jobs = 0
    kinds = ['two', 'one', 'const', 'near', 'rare', 'power', 'split', 'giant']
    while time.time()-t0 < lim:
        kd = kinds[(jobs+part) % 8]; N = r.choice([200, 330, 500]); m = r.choice([3, 6, 12]); Mg = r.choice([8, 12, 20, 30]); h = loads(kd, N, m, r)
        if 16*Mg > N: Mg = N//16
        adj = C.tree3(h); U = [0]
        if jobs % 3 == 2:                                                   # more nodes in U: new nodes joined to random old ones and to each other
            for _ in range(r.randint(1, 30)):
                a = len(adj); b = r.randrange(a); adj.append([b]); adj[b].append(a); U.append(a)
                for _ in range(r.randint(0, 40)): c = len(adj); adj.append([a]); adj[a].append(c)
        hi = C.split(adj, U); Lp = r.choice([20., 40., 1e9]); q = C.number(adj, U, hi, Mg, Lp, seed=jobs, random=jobs % 4 == 3); jobs += 1
        print(f"{kd:6s} hubs {N:5d} n {q['n']:7d} |U| {len(U):2d} group ~{2*Mg:3d} L {Lp:.0e} families {q['R']} groups {q['groups']} |W| {q['W']:4d} rho {q['rho']:5.1f} error {q['err']:4d} bound {q['bound']}", flush=True)
    print(dict(C.ST)); print({k: round(v, 3) for k, v in C.MX.items()})
