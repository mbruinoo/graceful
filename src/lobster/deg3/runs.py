"""Random lobster words over 0..3 with at least one bare run of 3, t spine nodes that carry something, end runs of 0 to 12: the lists of DEG3.md section 6.
usage: python3 runs.py SEED WORDS NMIN NMAX [TMIN TMAX] > list;  ./one 30000 12 2000000 4 < list > out;  python3 runs.py check out"""
import random, sys, collections
def nodes(w): return sum(1+int(c) for c in w)
def make(seed, words, lo, hi, t0=4, t1=8):
    random.seed(seed); o = []; d = 0
    while d < words:
        t = random.randint(t0, t1); r1 = random.randint(0, 12); r2 = random.randint(0, 12)
        m = ''.join(random.choice("123")+('0'*random.choice([0, 0, 0, 1, 1, 2, 3, 4, 6, 9]) if i < t-1 else '') for i in range(t))
        w = '0'*r1+m+'0'*r2; n = nodes(w)
        if '000' not in w or not lo <= n <= hi: continue
        d += 1
        for p in range(5):
            for q in range(p, 9):
                if not (len(w) % 2 and p == q): o.append(f"{n} {w} {p} {q}")
    random.shuffle(o); print('\n'.join(o))
def check(f):
    # rule: end on 0 after r bare nodes: q <= (r+1)//2 (same side) or r//2 impossible; (1,1) on different sides with both runs >= 3 impossible; all else possible
    ok = 0; zero = collections.Counter(); rest = collections.Counter(); wrong = 0
    for l in open(f):
        t = l.split()
        if t[0] not in ('Y', 'I', 'O'): continue
        w, p, q = t[2], int(t[3]), int(t[4]); same = len(w) % 2; r1 = len(w)-len(w.lstrip('0')); r2 = len(w)-len(w.rstrip('0'))
        lim = ((r1+1)//2 if same else r1//2) if r1 else -1
        rule = q <= lim if p == 0 else (p, q) == (1, 1) and not same and min(r1, r2) >= 3
        if rule and t[0] == 'Y': wrong += 1
        elif (t[0] == 'I') == rule and t[0] != 'O': ok += 1
        elif p == 0: zero["bare end, q-bound=%d %s" % (q-lim, t[0]) if r1 else "end not bare, q=%d %s" % (q, t[0])] += 1
        else: rest["(%d,%d) %s" % (p, q, t[0])] += 1
    print(ok, "as the rules say;", wrong, "against a proved rule; end on 0:", dict(zero), "; other:", dict(rest))
if sys.argv[1] == "check": check(sys.argv[2])
else: make(*map(int, sys.argv[1:]))
