"""Reader B's checks for notes/proofs/middle_case_B.md, written from the text. 1 the row of section 8 for the reserve; 2 equation (6), term by
term, and the tallies of the finish; 3 step 4 with path windows carried out; 4 the set D0 on random trees; 5 first numbers: two ends of a long edge."""
from fractions import Fraction as F
import random, math
import numpy as np
rnd = random.Random(7)
# 1. Lemma R, "M large", for theta_R <= 10^-25, in exact integers and fractions
short = 0
for z in (25, 26, 40, 90, 300):
    th = F(1, 10**z); p1 = th/10**19; need = []
    cube = (10**12/th**24)**3
    for M in (cube, F(10**40)/th):
        H = M+1; K = M/(3*10**7)-1; q = M/(18*10**8); m = F(1, 10**150)*th**24*(M+H); T3 = F(3, 2)*10**44*m
        a = 1300*(T3+3) <= th**24*K/12
        # error H^(j-1/3) <= half the mean, cubed: every mean has the form f*M^j or more; compare (2/f)^3*(H/M)^(3j-1) with M
        f = [th**24/(16*10**7), q*q/(M*M)*p1**5/2, q/M*p1**2/2, p1/200, F(9, 1000)*p1**2, F(4, 10**4)*p1**5/2, q*q/(M*M)*th**5/2, th**3/10**17]
        b = all((2/x)**3*F(11, 10) <= M for x in f)
        need.append((a, b, K >= 1000, q >= 28))
    assert all(need[0]); short += not all(need[1])
    # the row for the lists is larger: (10^4/(q alpha c(g) c(d) p1^4))^6 with c(g) <= p1^(g+1), g >= 10^18; already exponent 100 in place of g is enough
    assert (10**4/p1**104)**6 > cube
print(f'1. M >= (10^12/theta^24)^3 is enough for Lemma R in 5 of 5; 10^40/theta falls short in {short} of 5; the row for the lists exceeds it')
# 2. tallies, in units: delta*r, omega*H, constants
n = 0
def ok(c, t):
    global n; n += 1; assert c, t
for eta in (F(49, 100), F(1, 20), F(1, 10**5)):
    for be in (F(1), F(1, 10**30)):
        for d in (None, 1, 2, 7, 50):
            tau = min(eta**4/10**12, be/10); xi = eta/100; th = min(xi/2, tau/10**29); p1 = th/10**19; rho = th**24/10**150; c = lambda k: p1**(k+1)/40
            de = min(F(1, 100), rho/10**6); de = min(de, c(d)/(4000*d)) if d else de; c0 = F(1, 100); w = c0*de**2/10*de
            ok(5*de+8*de+200*de*(1+83*de) <= 215*de, '(6) per r'); ok(1+72+4 <= 77, '(6) omega H')                 # R = omega H+1; 8C+1 below 4 omega H
            ok(5+1+2*(4+10) <= 36, 'causes at one node'); ok(4*de+36*w <= 5*de, '5 delta')
            ok(xi*(1+6+14+de+1) <= 20 and xi <= 1, '(6) second claim'); ok(200*de*xi+de <= 201*de, 'members of A')
            T = lambda j, wH: 215*de*j+80*wH                                                                         # j, wH in units of H or Q or j
            ok(T(F(1, 100), c0*de**2)*F(101, 100) <= 3*de and 6*de < p1/4, 'step 1'); wj = 100*c0*de**2
            ok(T(1, wj)*F(101, 100) <= 300*de, 'T(j)')
            ok(600*de+3*de+(201*de+22*wj) <= 820*de < p1**2/11, 'step 4, leaves')
            ok(600*de+3*de+1200*de <= p1**4/40 and p1**4*(F(1, 11)-F(1, 40)-F(1, 100)) > 0, 'step 4, paths')
            L = T(F(21, 100), w); ok(L <= 46*de, 'long repairs'); ok(F(7, 100)*p1-(203+46)*de >= F(7, 100)*p1/2, 'half of the pairs')
            num = (201+1)*de+de; ln = 3*num+2*L+2*de; ok(ln <= 740*de, 'short lengths'); ok(num+6*ln < 5000*de < c(3), 'step 5')
            if d: ok(num+2*d*ln < 1700*d*de < c(d), 'step 6')
            ok(max(num+2*L+5*de+2*250*de, ln+3*250*de)*2 <= 2*2500*de*F(7, 10) and 2500*de*F(101, 100) <= rho, 'changes')
            # omega: sites and their numbers, routes A, B (n/H <= 20/19)
            Lw = 4*math.ceil(16+5/(4*de)); Lp = 30*Lw; x = F(20, 19)
            ok(75*Lp/(10**3*Lp/(c0*de**3)) <= F(9, 100)*c0*de**3/x and 4050*Lw/(5*10**4*Lw**2/(c0*de**3)) <= F(9, 100)*c0*de**3/Lw/x, 'site numbers')
            ok(15/(10**3*Lp/(c0*de**3)) <= F(9, 100)*c0*de**2/x and 27/(5*10**4*Lw**2/(c0*de**3)) <= F(9, 100)*c0*de**2/Lw/x, 'site counts')
print(f'2. {n} inequalities for (6), the finish and the sites hold')
# 3. step 4 with path windows: M numbers, random marks, open pairs with gap g, short lengths E1 used before, missing lengths in decreasing order
for trial in range(4):
    M = 60000; g = -M//1000; p = .7; G = np.random.default_rng(trial)
    P = G.random(M+1) < p; D = G.random(M+1) < p; D[8*M//10+1:] = False; D[0] = False
    used = set(); pairs = []
    for a in G.permutation(np.arange(46*M//100, 54*M//100)):
        a = int(a); b = a+g
        if a not in used and b not in used: used |= {a, b}; pairs.append((a, b)); P[a] = P[b] = False
    mu = len(pairs); E1 = set(map(int, G.choice(np.arange(33*M//100, 55*M//100), 60, replace=False)))
    F0 = set(map(int, G.choice(np.r_[0:M//8, M-M//8:M+1], 300, replace=False))); free = P.copy(); free[list(F0)] = False; short = D.copy(); short[list(E1)] = False
    miss = sorted(map(int, G.choice(np.arange(3000, M//5), 40, replace=False))); nums = []; lens = []; op = set(pairs); worst = 0; worstE = 0; few = 1
    for j in miss:
        x = np.arange(-(-2*j//5), 3*j//5+1); y = x+M-j; total = 0; best = None
        for a, b in pairs:
            la, lb = np.abs(a-x), np.abs(b-y); lst = P[x] & P[y] & D[la] & D[lb] & (la != lb); assert lst.sum() >= p**4*j/11; few = min(few, lst.sum()/(p**4*.2*j))
            assert la.min() > .33*M and lb.max() < .55*M and ((la == lb).sum() <= 1)
            byE = np.isin(la, list(E1)) | np.isin(lb, list(E1)); total += byE.sum()
            byn = np.isin(x, nums) | np.isin(y, nums); byl = np.isin(la, lens) | np.isin(lb, lens); assert byn.sum() <= len(nums) and byl.sum() <= 2*len(lens)
            worst = max(worst, byn.sum()/max(1, len(nums)), byl.sum()/max(1, 2*len(lens)))
            if (a, b) in op and best is None:
                good = np.nonzero(lst & free[x] & free[y] & short[la] & short[lb])[0]
                if len(good): best = (a, b, int(x[good[0]]), int(y[good[0]]))
        assert total <= 4*len(E1)*(.2*j+2); worstE = max(worstE, total/(4*len(E1)*(.2*j+2)))
        a, b, u, v = best; assert v-u == M-j and len({a, b, u, v}) == 4; op.discard((a, b)); free[[u, v]] = False; short[[abs(a-u), abs(b-v)]] = False; nums += [u, v]; lens += [abs(a-u), abs(b-v)]
    assert len(set(nums)) == 80 and len(set(lens)) == 80 and not set(lens) & E1 and not set(nums) & F0
    print(f'3. {mu} open pairs, 40 long lengths placed; smallest list {few:.2f} of its mean; loss by earlier short lengths, over all pairs, {worstE:.2f} of 4E(0.2j+2)')
# 4. the set D0: (a), (b), (c)
big = 0
for trial in range(3000):
    N = rnd.randint(20, 400); adj = [[] for _ in range(N)]
    for v in range(1, N): u = rnd.randrange(max(0, v-rnd.choice([1, 2, 3, 30])), v); adj[v].append(u); adj[u].append(v)
    ball = {}; cent = []
    for c in rnd.sample(range(N), N//rnd.choice([3, 5, 9])):       # disjoint balls of radius 1, no edge between two
        B = {c, *adj[c]}
        if all(u not in ball for v in B for u in [v, *adj[v]]): cent.append(c); ball.update({v: c for v in B})
    U = {v for v in range(N) if v not in ball and rnd.random() < .95}; D0 = set(); more = True
    while more:
        new = {v for v in U-D0 if sum(u in D0 or u in ball for u in adj[v]) >= 2}; more = bool(new); D0 |= new
    assert not D0 or len(D0) < len(cent); big = max(big, len(D0)); seen = set()
    for r in D0:
        if r in seen: continue
        st = [(r, None)]; seen.add(r)
        while st:
            v, f = st.pop(); assert sum(u in seen and u in D0 and u != f for u in adj[v]) - sum(1 for w, h in st if h == v) == 0
            for u in adj[v]:
                if u in D0 and u not in seen: seen.add(u); st.append((u, v))
    assert all(sum(u in D0 or u in ball for u in adj[v]) <= 1 for v in U-D0)
print(f'4. 3000 random trees: D0 smaller than the number of balls (largest {big}), a forest; other unplaced nodes see at most one of D0 and the balls')
# 5. an edge with a length M-j, j < r, both numbers in 0..M: both mobile ends among the r outer numbers, also at a site on a
for M in (30, 57):
    for a in (None, 0, 1, 4):
        for x in range(M+1):
            for y in ([a] if a is not None else range(M+1)):
                l = x-y if a is not None else abs(x-y)
                if l > 0:
                    r = M-l+1; assert min(x, M-x) < r and (a is not None or min(y, M-y) < r)
print('5. both ends of a long edge lie near the ends of 0..M')
