"""Exact / exhaustive small checks of steps 5-6 and the constants of BOUND.md section 9."""
import math, itertools, random
# steps 5,6: for random b, a, z data obeying (C): exactly one m in [k,2k)
def step56(k, trials=20000):
    for _ in range(trials):
        d = random.randint(6*k, 9*k); q = d + k*random.randint(5, 9)
        n1 = (q+3)//4
        a = [6]*k
        for _ in range(d-6*k): a[random.randrange(k)] += 1
        b = [12]*k
        for _ in range(2*d-12*k): b[random.randrange(k)] += 1
        s = (q-d)//k; N = [v+s for v in a]; M = [v+2*s for v in b]
        # pick sum z satisfying (C): 2 Z + n1 = 2 sum yN - sum lM
        rhs = (2*sum(y*N[y] for y in range(k)) - sum(l*M[l] for l in range(k)) - n1) % k
        sols = [Z for Z in range(k) if (2*Z - rhs) % k == 0]
        if not sols: continue
        Sz = random.choice(sols)
        J = [j for j in range(k-1) if sum(b[:j+1]) % 2]
        good = []
        for m in range(k, 2*k):
            if (len(J)+2*m-n1) % k: continue
            rest = b[:]; tops = []
            for j in J: rest[j]-=1; rest[j+1]-=1; tops.append((j+1, 1))
            dbl = [r//2 for r in rest]; assert all(r%2==0 and r>=0 for r in rest)
            for i in range(m):
                j=i%k; j1=(j+1)%k; dbl[j]-=1; dbl[j1]-=1; tops += [(j1,1),(j1,1)]
            assert min(dbl) >= 0
            tops += [(l,0) for l in range(k) for _ in range(dbl[l])]
            got=[0]*k
            for t,h in tops: got[t]+=1; got[(t-h)%k]+=1
            assert got == b and len(tops) == d
            Z = (sum(y*a[y] for y in range(k)) - sum(t for t,h in tops)) % k
            if Z == Sz: good.append(m)
        assert len(good) == 1, (k, good)
for k in range(2, 16): step56(k, 4000)
print('steps 5-6 ok k=2..15')
# constants of section 9, every k to 200000 then samples
worst = 0
for k in list(range(2, 200001)) + [10**i for i in range(6, 16)]:
    L = math.log(32*k*k); w = 3e5*L
    D = math.sqrt(6*w*L); beta = 2*D+9
    q = k*w/18
    dem0 = 2*beta + 6*math.log(8*k); sup0 = (q - math.ceil(q/4))/k/2
    dem1 = 11 + 6*math.log(8*k); sup1 = math.ceil(q/4)/k/2
    assert dem0 <= sup0 and dem1 <= sup1
    worst = max(worst, dem0/sup0)
    # flatness failure: 2k counts
    ex = D*D/(2*(2*w + 2*D/3))
    assert 2*k*2*math.exp(-ex) <= 1/(8*k)
    assert 2*k*math.exp(-sup1/4) <= 1/(8*k)          # patterns, mean/8
    s_lo = q/k - D - 1 - 6
    assert s_lo >= 0
    # section 8
    w8 = 7e4*L; D8 = math.sqrt(3*w8*L)
    assert 2*(2*D8+2) + 6*math.log(4*k) <= k*w8/18/(2*k)
    ex8 = D8*D8/(2*(w8 + D8/3))
    assert 4*k*math.exp(-ex8) <= 1/(8*k)
    n8 = max(k*w8, 180*(k-1)*k*math.log(8*k*k)); q8 = n8/18; V = (k-1)*q8/k; t = q8/(2*k)
    assert k*math.exp(-t*t/(2*(V + (k-1)*t/3))) <= 1/(8*k)
print('constants ok, worst demand/supply in class 0: %.3f' % worst)
# Chatterjee exponents
for k in range(2, 3000):
    l = math.log(8*k)
    for beta in (10, 100, 1e4, 1e7):
        t = beta+6*l; assert t*t/(4*beta+2*t) >= 2*l
    t = 5+6*l; assert t*t/(20+2*t) >= 2*l
print('Chatterjee exponents ok')
