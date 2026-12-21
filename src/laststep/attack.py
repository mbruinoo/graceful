# attack.py KIND N [COUNT SEED]: rooted trees with two spares at v, as bracket strings.
# three N: c with three stars of any sizes >= 1, or with one star and a second star hanging below a star (N ignored: 15 to 18 plus one).
# legs: v - c, c carries dots u_i each with a_i leaves (all partitions).  far: the same with v - x - c.  own: the u_i hang on v.  rand: random recursive trees.
import sys, random
def parts(s, k, lo=0):
    if k == 0:
        if s == 0: yield ()
        return
    for a in range(lo, s // k + 1):
        for r in parts(s - a, k - 1, a): yield (a,) + r
k, N = sys.argv[1], int(sys.argv[2])
if k in ('legs', 'far', 'own'):
    fix = {'legs': 4, 'far': 5, 'own': 3}[k]
    for h in range(2, N):
        s = N - fix - h
        if s < 0: break
        for p in parts(s, h, 1):
            b = ''.join('(' + '()' * a + ')' for a in reversed(p)); print({'legs': '(()()(%s))', 'far': '(()()((%s)))', 'own': '(()()%s)'}[k] % b)
elif k == 'three':
    st = lambda a: '(' + '()' * a + ')'; out = []
    for n in range(15, 19):
        s = n - 7; out += [(n, '(()()(' + st(s - a - b) + st(b) + st(a) + '))') for a in range(1, s) for b in range(a, s) if s - a - b >= b]
        s = n - 6; out += [(n, '(()()(' + st(a) + '(' + st(s - a - b) + '()' * b + ')))') for a in range(1, s) for b in range(1, s) if s - a - b >= 1]
    print('\n'.join(t for n, t in sorted(out)))
else:
    R = random.Random(int(sys.argv[4]))
    for _ in range(int(sys.argv[3])):
        n = N - 2; ch = [[] for _ in range(n)]
        for i in range(1, n): ch[R.randrange(max(0, i - 5) if k == 'deep' else 0, i)].append(i)
        r = R.randrange(n) if False else 0
        def st(i): return '(' + ''.join(sorted((st(c) for c in ch[i]), reverse=True)) + ')'
        print('(()()' + st(0)[1:])
