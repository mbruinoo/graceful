"""The counts of heights in unequal_B.md, added up with the page's own formulas for many k, Delta, Q.  One u for both parts (UNEQUAL.md) against u_j (here)."""
import math
def up(x):
    u = 1
    while u < x: u *= 3
    return u
def height(k, D, B, u):
    w = 3**k; K = 40*k*k+2
    return u+k*(2*u+K+3)+(B*u/w+2*k*D*D)*(K+3)+(2*k+4)*(K+3)+(K+3)
worst = {'B': 0, '15': 0, 'A': 0}; old = []
for k in range(8, 400, 7):
    w = 3**k
    for m in (w//2000, w//5999):
        for D in (3, 4, 10, 100, 10**4):
            if D > m: continue
            for Q in (2, k, k*k, k**4):
                if m < Q: continue
                for B in {m//Q, m//2, m}:
                    if B < max(1, m/Q): continue
                    u = min(w, up(max(81*D, 4*D*D*w/B))); assert B*u/w <= 12*D*D
                    worst['B'] = max(worst['B'], height(k, D, B, u)/(160*D*D*k**3+153000*k*D*D*Q))
                if D == 3: u = min(w, up(max(81*D, 4*D*D*Q*w/m))); old.append((height(k, D, m//4, u)/(D*D*(k**3+k*Q)), k, Q))
            B = -(-m//(2*D)); u = min(w, up(max(81*D, 4*D*D*w/B)))
            worst['15'] = max(worst['15'], height(k, D, B, u)/(160*D*D*k**3+306000*k*D**3))
            K = 40*k*k+2; worst['A'] = max(worst['A'], ((K+2)+(D+2*k*D*D)*(K+3)+(2*k+4)*(K+3))/(160*D*D*k**3))
print('largest height / bound of the page (must be <= 1):', {a: round(b, 3) for a, b in worst.items()}); assert max(worst.values()) <= 1
r = {q: max(x[0] for x in old if x[2] == x[1]**q) for q in (1, 2, 4)}; print('with ONE u for both parts, height / (Delta^2 (k^3+kQ)), largest up to k = 400: Q = k, k^2, k^4:', {a: round(b) for a, b in r.items()}, '(grows with k for Q = k^2: the break)')
l = math.log; c = .92
for D in (3, 10, 1000):
    for L in (20, 100, 10**4):
        h = 160*D*D*(c*L)**3+306000*c*L*D**3; assert 10**12*D*D*L**3+2*10**15*D**3*L >= 6000*(10**6+2.24)*h
print('constants of Theorem 15 enough for R >= 10^6 h')
