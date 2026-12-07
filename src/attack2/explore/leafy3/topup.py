# After the T3 run, is arm u3 a receiver of some usable gap (so a second run b^x or a^x can top it up)?
import sys
from three import t3_plan
from lib3 import run_word, catalogue, adj
cnt = good = 0; bad = []
for beta in range(1, 6):
    for s3 in range(2, 2 * beta + 2):
        for s1 in range(s3, 9):
            for s2 in range(1, 9):
                p = t3_plan(beta, s1, s2, s3)
                # track u3: label j in the seed; follow its label through the run
                E = p['seed']; g = p['g']; r = p['r']; u3 = p['j']
                for ch in p['word']:
                    t = g - r if ch == 'a' else g + r - 1
                    from lib3 import insert
                    E = insert(E, g, t)
                    if u3 >= g: u3 += 1
                    if ch == 'b': g += 1
                rec = {(gg, rr) for gg, t, rr in catalogue(E) if t == u3 and 1 <= gg <= len(E)}
                cnt += 1
                if rec: good += 1
                else: bad.append((beta, s1, s2, s3))
print(f'T3 runs: {cnt}; u3 is a receiver of an interior usable gap afterwards in {good}; not in {len(bad)}', bad[:10])
from collections import Counter
print(Counter((b[2] % 2) for b in bad))
