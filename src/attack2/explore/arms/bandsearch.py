# Search "band labellings" of F(beta,s,k): c = 0, c's neighbours = bottom block 1..p and top block
# m-q+1..m (p+q = beta+k), all k*s arm leaves in the band p+1..m-q.  Band position i = 1..s*k
# (label p+i).  Bottom arm b in 1..p: band length lam = i-b; top arm tau in 1..q: lam = s*k+tau-p-i.
# Peeling criterion (see REPORT): B-lengths increase with position, T-lengths decrease with position,
# and the sets I_i (T-leaves that must be removed before B-leaf i) form a chain.
# Usage: python3 bandsearch.py beta s k [p] [twins] [max]
import sys
def chain_ok(seq):
    # seq: list of (type, lam) by position
    T = [(i, l) for i, (t, l) in enumerate(seq) if t == 'T']
    sets = []
    for i, (t, l) in enumerate(seq):
        if t != 'B': continue
        cp = sum(1 for j, _ in T if j < i); cl = sum(1 for _, mu in T if mu > l)
        sets.append((min(cp, cl), max(cp, cl)))
    for a in sets:
        for b in sets:
            if not ((a[0] <= b[0] and b[1] <= a[1]) or (b[0] <= a[0] and a[1] <= b[1])): return False
    return True
def search(beta, s, k, p, twins=False, maxsol=5):
    q = beta + k - p; N = s * k; sols = []
    used = [False] * (N + 1); cnt = {}; seq = []; arm = []
    def rec(i, lastB, lastT):
        if len(sols) >= maxsol: return
        if i > N:
            if sum(1 for a in cnt if cnt[a] == s) == k and chain_ok(seq): sols.append(list(arm))
            return
        if twins and arm and cnt[arm[-1]] % s != 0:
            opts = [arm[-1]]
        else:
            opts = [('B', b) for b in range(1, p + 1)] + [('T', t) for t in range(1, q + 1)]
        for a in opts:
            c = cnt.get(a, 0)
            if c >= s: continue
            if c == 0 and sum(1 for x in cnt if cnt[x] > 0) >= k: continue
            lam = i - a[1] if a[0] == 'B' else N + a[1] - p - i
            if lam < 1 or lam > N or used[lam]: continue
            if a[0] == 'B' and lam <= lastB: continue
            if a[0] == 'T' and lam >= lastT: continue
            used[lam] = True; cnt[a] = c + 1; seq.append((a[0], lam)); arm.append(a)
            rec(i + 1, lam if a[0] == 'B' else lastB, lam if a[0] == 'T' else lastT)
            used[lam] = False; cnt[a] = c; seq.pop(); arm.pop()
            if cnt[a] == 0: del cnt[a]
    rec(1, 0, N + 1)
    return sols
if __name__ == '__main__':
    beta, s, k = map(int, sys.argv[1:4])
    ps = [int(sys.argv[4])] if len(sys.argv) > 4 and sys.argv[4] != '-' else range(0, beta + k + 1)
    tw = len(sys.argv) > 5 and sys.argv[5] == 'twins'; mx = int(sys.argv[6]) if len(sys.argv) > 6 else 3
    for p in ps:
        S = search(beta, s, k, p, tw, mx)
        for a in S: print(f'beta={beta} s={s} k={k} p={p} q={beta+k-p}:', ' '.join(f'{t}{x}' for t, x in a))
