# Star-skeleton leafy trees: centre 0 with beta leaves and k >= 3 arms with s_i >= 1 leaves.
# Usage: genstar.py NMIN NMAX [kmin]   -> lines "S<beta>;s1,s2,.. edges"  (s non-increasing)
import sys
def parts(total, k, mx):
    if k == 0:
        if total == 0: yield ()
        return
    for f in range(min(mx, total - (k - 1)), 0, -1):
        for rest in parts(total - f, k - 1, f): yield (f,) + rest
def tree(beta, s):
    E = []; nxt = 1
    for _ in range(beta): E.append((0, nxt)); nxt += 1
    arms = []
    for si in s: E.append((0, nxt)); arms.append(nxt); nxt += 1
    for u, si in zip(arms, s):
        for _ in range(si): E.append((u, nxt)); nxt += 1
    return E
if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); kmin = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    for n in range(a, b + 1):
        for k in range(kmin, n):
            for beta in range(1, n):
                rest = n - 1 - k - beta
                if rest < k: continue
                for s in parts(rest, k, rest):
                    print(f'S{beta};' + ','.join(map(str, s)), ' '.join(f'{x}-{y}' for x, y in tree(beta, s)))
