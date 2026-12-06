# ee_negctl.py -- negative controls: checkers must reject perturbed cores and placements.
import json, random, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_lib import check_tree, core_A4, core_hyp_A4
from ee_a3 import parse, hyp, place, D3
random.seed(7); rej = tot = 0
# 1. perturbed A=3 cores (one coordinate changed by +-1 or two coordinates of different stems swapped)
for fn in ['certs_hook.jsonl', 'certs_u0.jsonl']:
    for line in open(D3 + fn):
        d = json.loads(line)
        for _ in range(40):
            st = parse(d); J = d['J']
            i = random.randrange(J); x = st[i]
            r = random.random()
            if r < 0.4: k = random.randrange(3); x['c'][k] += random.choice((-1, 1))
            elif r < 0.7: j = random.randrange(2); a, f = x['leaves'][j]; x['leaves'][j] = (a, f + random.choice((-1, 1)))
            else:
                j = random.randrange(J)
                if j == i: continue
                k = random.randrange(3); x['c'][k], st[j]['c'][k] = st[j]['c'][k], x['c'][k]
            tot += 1; ok, _ = hyp(J, 3, 2, st)
            rej += (not ok)
print("A=3 core perturbations rejected by hypotheses: %d / %d" % (rej, tot))
# 2. perturbed trees: swap the labels of two vertices
rej = tot = 0
for line in open(D3 + 'certs_u0.jsonl'):
    d = json.loads(line); J = d['J']; st = parse(d); ok, info = hyp(J, 3, 2, st)
    for M in (2, 3, 7):
        E = place(J, 3, 2, st, info, M); m = len(E)
        for _ in range(30):
            a, b = random.sample(range(m + 1), 2)
            sw = lambda v: b if v == a else (a if v == b else v)
            E2 = [(sw(x), sw(y)) for x, y in E]
            tot += 1; rej += check_tree(J, 3, [M] * J, E2) is not True
print("label swaps in A=3 trees rejected by tree checker: %d / %d" % (rej, tot))
# 3. wrong size request
print("wrong sizes rejected:", check_tree(8, 3, [3] * 7 + [2], place(8, 3, 2, parse(json.loads(open(D3 + 'certs_u0.jsonl').readline())), None, 2)))
