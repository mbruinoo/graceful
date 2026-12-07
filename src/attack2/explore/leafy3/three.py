# Theorem T3 (three arms, one run): explicit seed, gap and word; every step checked against Lemma IC
# and the final tree compared with the target.  Usage: python3 three.py [Nmax]
import sys
from lib3 import norm, adj, catalogue, insert, canon, draw, run_word
from genstar import tree

def t3_plan(beta, s1, s2, s3):
    """u1 = arm s1 (seed-left), u2 = arm s2 (c's new child, fed last), u3 = arm s3 (seed-right, 2 <= s3 <= 2beta+1)."""
    for d in range(beta // 2 + 1):
        t3 = beta - 2 * d
        if not (t3 + 1 <= s3 <= d + 2 * t3 + 1 and s1 >= t3 + 1): continue
        g = min(s3 - t3, d + t3 + 1); i = s3 - t3 - g; z = d + t3 + 2 - g
        assert 0 <= i <= z - 1 and g >= 1
        j = g + d; c = j + t3 + 1; t1 = s1 - t3 - 1
        E = [(i_, c) for i_ in range(j + 1)] + [(j, j + l) for l in range(1, t3 + 1)] + [(0, c + l) for l in range(1, t1 + 1)]
        word = 'b' * z + 'a' * (t3 + 1) + 'b' * (s3 - t3) + 'a' * s2
        return dict(d=d, t3=t3, t1=t1, g=g, i=i, z=z, j=j, c=c, r=c - g + 1, seed=norm(E), word=word)
    return None

def t3_build(beta, s1, s2, s3, check=True):
    p = t3_plan(beta, s1, s2, s3)
    if p is None: return None
    E, _ = run_word(p['seed'], p['g'], p['r'], p['word'], check=check)
    return p, E

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    tried = ok = 0
    for beta in range(1, 9):
        for s3 in range(2, 2 * beta + 2):
            for s1 in range(1, 13):
                for s2 in range(1, 13):
                    if 1 + beta + 3 + s1 + s2 + s3 > N: continue
                    res = t3_build(beta, s1, s2, s3)
                    if res is None: continue      # (only s1 < s3 can be refused; then swap roles)
                    tried += 1; p, E = res
                    ok += canon(list(E)) == canon(tree(beta, (s1, s2, s3)))
    print(f'T3 one-run construction: {tried} parameter sets (n <= {N}), {ok} built the right tree, every insertion checked (Lemma IC)')
