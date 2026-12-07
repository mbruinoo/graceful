"""Family E with EVERY solution sigma of CP(m,u), m <= 4 (proof is generic in sigma),
plus negative controls for the checker."""
import itertools, referee as R
def E_with(m, u, sig):
    t = 2*m+1+u; n = 2*m+1-u; base = m+t; beta = {}
    for i in range(1, u+1): beta[m+2*i] = m+i; beta[3*t+1-m-2*i] = m+t+1-i
    for i in range(1, n+1): beta[t+u+i] = m+u+n+1-sig[i]
    legs = [(base+p-x, base+p) for p, x in beta.items()]
    legs += [(x+base+3*t+1-p, x) for p, x in beta.items()]
    return legs
tot = 0
for m in range(1, 5):
    for u in range(0, m+2):
        n = 2*m+1-u
        for perm in itertools.permutations(range(1, n+1)):
            sig = dict(zip(range(1, n+1), perm))
            if R.cp_ok(m, u, sig):
                tot += 1; assert R.is_top_block(m, 4*m+2+2*u, E_with(m, u, sig)) is None
print('all CP solutions, m <= 4: E blocks checked', tot)
# negative controls
L = R.R3_mine(2); a, b = L[0]
assert R.is_top_block(2, 15, L[1:]) is not None
assert R.is_top_block(2, 15, [(b, a)] + L[1:]) is not None   # swap inner/outer
print('negative controls rejected')
