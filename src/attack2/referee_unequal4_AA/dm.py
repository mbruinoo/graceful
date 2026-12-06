# Referee AA: exact displacement-multiset (DM) tests and the brute-force checks of U.4a, U.7a, U.8,
# the majorisation remark, and the exact Deal-Lemma coverage with the 22.8 core.
import sys, itertools
from functools import lru_cache
from collections import Counter
from run import vectors, u6_data, profile, skel_S

def is_dm(ms):
    """ms: Counter value->count. Is there a permutation of [1,n] with exactly these displacements?"""
    n = sum(ms.values())
    if n == 0: return True
    vals = sorted(v for v in ms if ms[v])
    if sum(v * c for v, c in ms.items()) != 0: return False
    if any(abs(v) > n - 1 for v in vals): return False
    if all(v % 2 == 0 for v in vals):          # Prop U.4 split (used only as a speed-up; checked separately)
        return dm_even(ms)
    return dm_direct(ms)

def dm_direct(ms):
    n = sum(ms.values()); vals = sorted(ms)
    @lru_cache(maxsize=None)
    def go(x, used, cnt):
        if x > n: return True
        for i, v in enumerate(vals):
            if cnt[i] and 1 <= x + v <= n and not (used >> (x + v)) & 1:
                c2 = list(cnt); c2[i] -= 1
                if go(x + 1, used | (1 << (x + v)), tuple(c2)): return True
        return False
    return go(1, 0, tuple(ms[v] for v in vals))

def dm_even(ms):
    half = Counter({v // 2: c for v, c in ms.items() if c})
    n = sum(half.values()); n1 = (n + 1) // 2
    vals = sorted(half)
    for parts in itertools.product(*[range(half[v] + 1) for v in vals]):
        if sum(parts) != n1: continue
        Y1 = Counter({v: p for v, p in zip(vals, parts) if p}); Y2 = Counter({v: half[v] - p for v, p in zip(vals, parts) if half[v] - p})
        if sum(v * c for v, c in Y1.items()) != 0: continue
        if dm_direct_safe(Y1) and dm_direct_safe(Y2): return True
    return False

def dm_direct_safe(ms):
    n = sum(ms.values())
    if n == 0: return True
    if sum(v * c for v, c in ms.items()) != 0 or any(abs(v) > n - 1 for v in ms if ms[v]): return False
    return dm_direct(Counter({v: c for v, c in ms.items() if c}))

def deal_possible(J, sizes, base=2):
    """exact: can the Deal Lemma with the 22.8 core (shifts 2(j-k)) give this size vector?"""
    k = (J - 1) // 2; sh = [2 * (j - k) for j in range(J)]
    inc = [s - base for s in sizes]
    seen = set()
    for perm in set(itertools.permutations(inc)):
        ms = Counter()
        for t, d in zip(sh, perm): ms[t] += d
        key = tuple(sorted(ms.items()))
        if key in seen: continue
        seen.add(key)
        if is_dm(ms): return True
    return False

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'split':     # check Prop U.4 against the direct test on random even multisets
        import random; rnd = random.Random(3); bad = 0; cnt = Counter()
        for it in range(3000):
            n = rnd.randint(1, 10); ms = Counter(2 * rnd.randint(-(n // 2), n // 2) for _ in range(n))
            tot = sum(v * c for v, c in ms.items())
            if tot != 0: continue
            a, b = dm_direct(ms) if all(abs(v) <= n - 1 for v in ms) else False, dm_even(ms)
            cnt[a] += 1; bad += a != b
        print('U.4 split vs direct: disagreements', bad, 'cases', dict(cnt))
    if what == 'u4a':
        for J in range(5, 14, 2):
            k = (J - 1) // 2; ok = []
            for r in range(1, J + 1):
                for U in itertools.combinations(range(-k, k + 1), r):
                    if is_dm(Counter(2 * h for h in U)): ok.append(U)
            wins = [tuple(range(-a, a + 1)) for a in range(k + 1)]
            print('J', J, 'distinct-hub rows:', len(ok), 'equal to the windows W_a:', sorted(ok) == sorted(wins))
    if what == 'u7a':
        for J in (8, 14, 16):
            S = sorted(skel_S(J)); ok = []
            for r in range(1, J + 1):
                for U in itertools.combinations(S, r):
                    if sum(U) == 0 and max(abs(u) for u in U) <= r - 1 and is_dm(Counter(U)): ok.append(U)
            k = J // 2
            claim = [(0,)] + [tuple(sorted(t for t in S if abs(t) <= 2 * a - 1)) for a in range(2, k + 1)]
            print('J', J, 'rows found', len(ok), 'equal to {0} and Q_2..Q_k:', sorted(ok) == sorted(claim))
    if what == 'major':
        # smallest D where "sum 0 and top-j sums <= j(D-j)" holds but no DM
        for D in range(1, 8):
            first = []
            for ms in itertools.combinations_with_replacement(range(-(D - 1), D), D):
                if sum(ms) != 0: continue
                srt = sorted(ms, reverse=True)
                if all(sum(srt[:j]) <= j * (D - j) for j in range(1, D + 1)) and not dm_direct(Counter(ms)):
                    first.append(ms)
            print('D', D, 'majorisation passes but not DM:', len(first), first[:3])
    if what == 'cover':
        for J, H in [(5, 8), (7, 5), (9, 4), (11, 3)]:
            tot = cov = odd1 = cov1 = 0; miss = []
            for s in vectors(J, 2, H):
                tot += 1; d = deal_possible(J, s); cov += d
                if u6_data(J, s) is not None:
                    odd1 += 1; cov1 += d
                    if not d: miss.append(tuple(s))
            # classify misses as U.8 (alpha)/(beta)
            def alpha(s): return set(s) <= {2, 3} and s.count(3) % 2 == 0 and s.count(3) > 0
            def beta(s):
                C = Counter(s); big = [v for v in C if v != 2]
                return len(big) == 1 and C[big[0]] == 2 and big[0] % 2 == 1 and big[0] >= 3
            others = [s for s in miss if not (alpha(list(s)) or beta(list(s)))]
            print('J', J, 'H', H, 'vectors', tot, 'deal-exact', cov, '1odd', odd1, 'covered', cov1, 'missed not U.8:', others)
    if what == 'u8':
        for J in (5, 7, 9):
            k = (J - 1) // 2; sh = [2 * (j - k) for j in range(J)]; viol = 0; tests = 0
            for r in range(2, J + 1, 2):            # (alpha): even number of 3's, d in {0,1}
                for U in itertools.combinations(range(J), r):
                    tests += 1; viol += is_dm(Counter(sh[i] for i in U))
            for v in (3, 5, 7, 9):                  # (beta)
                for i, j in itertools.combinations(range(J), 2):
                    tests += 1; viol += is_dm(Counter({sh[i]: v - 2}) + Counter({sh[j]: v - 2}))
            print('U.8 J', J, 'tests', tests, 'deals found (should be 0):', viol)
