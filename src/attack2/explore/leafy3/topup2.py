# Two runs for three arms: T3 run with u3 reduced to s3' (2 <= s3' <= 2beta+1), then top u3 up.
# Try every parameter choice (d, g, i) of the T3 family; report which (beta, s2 parity) admit a top-up.
import sys
from lib3 import norm, catalogue, insert
def variants(beta, s1, s2, s3):
    for d in range(beta // 2 + 1):
        t3 = beta - 2 * d
        if not (t3 + 1 <= s3 <= d + 2 * t3 + 1 and s1 >= t3 + 1): continue
        for g in range(1, d + t3 + 2):
            i = s3 - t3 - g; z = d + t3 + 2 - g
            if not (0 <= i <= z - 1): continue
            j = g + d; c = j + t3 + 1; t1 = s1 - t3 - 1
            E = [(x, c) for x in range(j + 1)] + [(j, j + l) for l in range(1, t3 + 1)] + [(0, c + l) for l in range(1, t1 + 1)]
            yield dict(d=d, t3=t3, g=g, i=i, z=z, j=j, c=c, r=c - g + 1, seed=norm(E), word='b' * z + 'a' * (t3 + 1) + 'b' * (s3 - t3) + 'a' * s2)
def receivers_after(p):
    E = p['seed']; g = p['g']; r = p['r']; u3 = p['j']
    for ch in p['word']:
        t = g - r if ch == 'a' else g + r - 1
        E = insert(E, g, t)
        if u3 >= g: u3 += 1
        if ch == 'b': g += 1
    return E, u3, [(gg, rr, 'a' if t < gg else 'b') for gg, t, rr in catalogue(E) if t == u3 and 1 <= gg <= len(E)]
if __name__ == '__main__':
    for beta in range(1, 5):
        for s2 in range(1, 8):
            found = []
            for s3 in range(2, 2 * beta + 2):
                for p in variants(beta, 9, s2, s3):
                    E, u3, rec = receivers_after(p)
                    if rec: found.append((s3, p['d'], p['g'], p['i'], rec[0]))
            print(f'beta={beta} s2={s2}: top-up possible in {len(found)} variants', found[:3])
