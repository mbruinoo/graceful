import copy, random, sys
from collections import Counter
import ref_rule as R, sym_check as S

# 1. symbolic pieces == actual cap graph at several n
def expand(c, n):
    deg, lab, target, fam = S.symbolic_pieces(c)
    ev = lambda f: f[0]+f[1]*n
    D = Counter(); L = Counter()
    for lo, hi, w in deg:
        for x in range(ev(lo), ev(hi)+1): D[x] += w
    for lo, hi, s in lab:
        for x in range(ev(lo), ev(hi)+1, s): L[x] += 1
    return D, L
bad = 0
for c in (2,3,5,6,8,9):
    for n in (20, 31, 50):
        E = R.pattern_cap(c, n)
        D = Counter(); L = Counter()
        for u,w,lab in E: D[u]+=1; D[w]+=1; L[lab]+=1
        D2, L2 = expand(c, n)
        if +D != +D2 or +L != +L2: bad += 1; print("MISMATCH pieces vs graph", c, n)
print("symbolic pieces match pattern graph for all caps at n=20,31,50: mismatches =", bad)

# 2. mutation controls on cap data
random.seed(1)
def mutants(c):
    d = R.CAP[c]
    beta,g,J0,J1,small,cross,bottom,top,diff = d
    out = []
    def mk(**kw):
        t = dict(beta=beta,g=g,J0=J0,J1=J1,small=list(small),cross=list(cross),bottom=list(bottom),top=list(top),diff=diff); t.update(kw)
        return (t['beta'],t['g'],t['J0'],t['J1'],t['small'],t['cross'],t['bottom'],t['top'],t['diff'])
    out.append(("beta+1", mk(beta=beta+1))); out.append(("beta-1", mk(beta=beta-1)))
    out.append(("g+2", mk(g=g+2))); out.append(("g-2", mk(g=g-2)))
    for name, lst in (("small",small),("cross",cross),("bottom",bottom),("top",top)):
        for i in range(len(lst)):
            l2 = lst[:i]+lst[i+1:]; out.append(("drop %s[%d]"%(name,i), mk(**{name:l2})))
            for dx,dy in ((0,1),(1,0)):
                l3 = list(lst); l3[i] = (lst[i][0]+dx, lst[i][1]+dy); out.append(("%s[%d]+(%d,%d)"%(name,i,dx,dy), mk(**{name:l3})))
    return out
for c in (3,6,9,2,5,8):
    nn = 60
    det_num = det_sym = tot = neutral = 0
    miss = []
    for nm, dat in mutants(c):
        tot += 1
        E = R.pattern_cap(c, nn, {c: dat})
        ok, _ = R.check_cap(E, c, nn)
        try:
            N, probs, *_ = S.analyse(c, {c: dat}); symok = not probs
        except Exception as ex:
            symok = False
        if ok and nm.startswith("g") is False and False: pass
        if ok: neutral += 1
        det_num += (not ok); det_sym += (not symok)
        if ok != symok: miss.append(nm)
    print("cap_%d: %d mutants; rejected by numeric check at n=60: %d; rejected by symbolic: %d; disagreements: %s" % (c, tot, det_num, det_sym, miss))

# 3. deal-checker controls
L = R.deal(40)
assert R.check_deal(L, 40)[0]
tests = {}
a = list(L); a[0] = (a[0][0], a[1][1]); a[1] = (a[1][0], L[0][1]); tests["swap outer labels of two legs"] = a
a = list(L); a[3] = (a[3][1], a[3][0]); tests["reverse one leg"] = a
a = list(L); a[5] = (a[5][0]+1, a[5][1]); tests["bump an inner label"] = a
a = list(L)[:-1]; tests["drop a leg"] = a
a = list(L); a[2] = a[1]; tests["duplicate a leg"] = a
for nm, t in tests.items():
    print("deal checker rejects '%s':" % nm, not R.check_deal(t, 40)[0])
# a known bad spider labelling: legs (3,1),(2,4) lengths 3,2 / 2,2 not distinct
print("checker rejects length repeat:", not R.check_deal([(3,1),(2,4)], 2)[0])
# alternate check: k with wrong cap stored (corrupt STORED) must fail rule
R.CACHE.clear(); old = R.STORED[(9,3)]; R.STORED[(9,3)] = old.replace("5+9", "5+10")
ok = R.check_k(3*3+9+... if False else 3*3+9, True) if False else None
k = 3*3+9  # k=18 uses cap_9(3)? n=(18-9)/3=3 -> yes
print("corrupted stored cap_9(3): rule k=%d accepted? %s" % (k, R.check_k(k)[0]))
R.STORED[(9,3)] = old; R.CACHE.clear()
print("restored: rule k=%d accepted? %s" % (k, R.check_k(k)[0]))
# difference edge traversed backwards (x*->o*): leg labels (i*, x*) instead of (i*, o*) -> must be rejected
E = R.build(8); E2 = []
for (u,w,l) in E:
    E2.append((w,u,l) if R.is_diff((u,w,l)) else (u,w,l))
legs = [lp for lp, _ in R.legs_from_graph(E2)]
print("diff edge reversed: deal accepted?", R.check_deal(legs, 8)[0])
