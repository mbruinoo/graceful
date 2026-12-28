#!/usr/bin/env python3
# scan.py N [maxletters]: lobsters of 1..3 spine nodes with at most N nodes; do the pair rules keep every request (p,q)?
# Writes met.tsv (cache) in $PAIRS_CACHE or /tmp/pairs; prints a table per rule.
import sys, os, subprocess, itertools, collections
here = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]); K = int(sys.argv[2]) if len(sys.argv) > 2 else 3
cache = os.environ.get('PAIRS_CACHE', '/tmp/pairs'); os.makedirs(cache, exist_ok=True)
met = {}
cf = os.path.join(cache, 'met.tsv')
if os.path.exists(cf):
    for l in open(cf):
        w, n, A, B, one, r = l.split(); met[w] = (int(A), int(B), int(one), r)

def size(L): return 1 + sum(j + 2 - 1 for j in L)          # spine node + each branch (centre + j leaves)
def show(L): return ''.join(map(str, L)) or '-'
def word(W): return '|'.join(show(L) for L in W)
def canon(W):                                              # a word and its reverse are one tree
    return W
def letters(maxsize):
    out = []
    def rec(L, start, left):
        out.append(L)
        if len(L) == 6: return
        for j in range(start, 5):
            if j + 1 <= left: rec(L + (j,), j, left - j - 1)
    rec((), 0, maxsize - 1); return out

def solve(words):
    need = sorted({w for w in words if w not in met})
    if not need: return
    out = subprocess.run([os.path.join(here, 'met')], input='\n'.join(need) + '\n', capture_output=True, text=True, check=True).stdout
    with open(cf, 'a') as f:
        for l in out.splitlines():
            w, n, A, B, one, r = l.split(); met[w] = (int(A), int(B), int(one), r); f.write(l.replace(' ', '\t') + '\n')

LS = letters(N)
base = []
def words(k):
    for W in itertools.product(LS, repeat=k):
        # ends of a longer spine must carry something or the word is a shorter lobster written longer; kept anyway (letters are free)
        if sum(size(L) for L in W) <= N: yield W
for k in range(1, K + 1): base += list(words(k))

# rules: (name, how it changes letter L; returns (new letter, copies of the pair's kind already there) or None)
rules = []
for j in range(5):
    rules.append(('add2x%d' % j, lambda L, j=j: (tuple(sorted(L + (j, j))), L.count(j)) if len(L) <= 6 else None))
    rules.append(('add4x%d' % j, lambda L, j=j: (tuple(sorted(L + (j,) * 4)), L.count(j)) if len(L) <= 4 else None))
for j in range(5):
    def f(L, j=j):
        if j not in L: return None
        M = list(L); M.remove(j); M.append(j + 2); return (tuple(sorted(M)), L.count(j + 2))
    rules.append(('leaf2on%d' % j, f))

cases = []
for W in base:
    for i, L in enumerate(W):
        for name, f in rules:
            r = f(L)
            if r is None: continue
            M, c = r
            V = W[:i] + (M,) + W[i + 1:]
            if sum(size(x) for x in V) <= N + 8: cases.append((name, c, W, i, V))
if __name__ == '__main__':
    solve([word(W) for W in base])
    solve([word(c[4]) for c in cases])
    stat = collections.defaultdict(lambda: [0, 0, 0, 0, 0])   # cases, failing cases, requests, lost, lost even with a shift
    ex = {}; s5 = collections.Counter()
    for name, c, W, i, V in cases:
        A, B, one, r = met[word(W)]; A2, B2, one2, r2 = met[word(V)]
        dA, dB = A2 - A, B2 - B
        lost = []; hard = []; req = 0
        for p in range(A):
            for q in range(B):
                if r[p * B + q] != '1': continue
                req += 1
                if r2[p * B2 + q] == '1': continue
                lost.append((p, q))
                if one: alt = [p, p + dA]; ok = any(r2[x] == '1' for x in alt)
                else: ok = any(r2[x * B2 + y] == '1' for x in (p, p + dA) for y in (q, q + dB))
                if not ok:
                    hard.append((p, q))
                    cells = [r2[x] for x in alt] if one else [r2[x * B2 + y] for x in (p, p + dA) for y in (q, q + dB)]
                    if '0' in cells: s5[(name, min(c, 3))] += 1      # impossible although counting allows it
        s = stat[(name, min(c, 3))]; s[0] += 1; s[1] += bool(lost); s[2] += req; s[3] += len(lost); s[4] += len(hard)
        if lost:
            k = (name, min(c, 3)); cur = ex.get(k)
            if cur is None or met[word(W)][0] + met[word(W)][1] < cur[0]:
                ex[k] = (met[word(W)][0] + met[word(W)][1], word(W), i, word(V), lost[:4], hard[:4])
    q = sum(v[3].count('?') for v in met.values())
    print('N=%d letters=%d words=%d cases=%d undecided=%d' % (N, K, len(base), len(cases), q))
    print('rule      already  cases failing requests lost hard not_by_counting   smallest failure')
    for k in sorted(stat):
        s = stat[k]; e = ex.get(k)
        print('%-9s %d  %6d %6d %8d %6d %6d %6d   %s' % (k + tuple(s) + (s5[k],) + ((('%s -> %s at %d lost %s hard %s' % (e[1], e[3], e[2], e[4], e[5])),) if e else ('',))))
