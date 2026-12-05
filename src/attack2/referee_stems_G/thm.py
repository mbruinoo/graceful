import itertools, random, sys
from ref import *

def slot_pairings(J, hooked):
    """all (H, e) with e: H->[J+1,2J] bijection, d values 1..J once; hooked forces e(J)=J+1,e(J+1)=2J."""
    res = []
    slots = rng(J+1, 2*J)
    # choose for each d in 1..J a slot; hub = slot-d ; hubs distinct, in [1,2J]
    def rec(d, usedslot, hubs, e):
        if d > J:
            res.append(dict(e)); return
        for sl in slots:
            if sl in usedslot: continue
            h = sl - d
            if h < 1 or h in hubs: continue
            usedslot.add(sl); hubs.add(h); e[h] = sl
            rec(d+1, usedslot, hubs, e)
            usedslot.discard(sl); hubs.discard(h); del e[h]
    rec(1, set(), set(), {})
    if hooked:
        res = [e for e in res if J in e and J+1 in e and e[J]==J+1 and e[J+1]==2*J]
    return res

def leaf_pairings(J, e, hooked):
    H = sorted(e)
    free = sorted(set(rng(1,2*J)) - set(e))
    # hub multiset of leaf-receivers
    hubs = [h for h in H if not (hooked and h==J)] + ([J+1] if hooked else [])
    out = []
    def rec(i, usedleaf, usedlen, asg):
        if i == len(hubs):
            out.append(list(asg)); return
        h = hubs[i]
        for l in free:
            if l in usedleaf: continue
            L = abs(l-h)
            if L<1 or L>J or L in usedlen: continue
            usedleaf.add(l); usedlen.add(L); asg.append(l)
            rec(i+1, usedleaf, usedlen, asg)
            usedleaf.discard(l); usedlen.discard(L); asg.pop()
    rec(0,set(),set(),[])
    return hubs, out

for hooked in (True,):
    for J in range(2, 11):
        sp = slot_pairings(J, hooked)
        nsol = 0; tested = 0
        for e in sp:
            hubs, lp = leaf_pairings(J, e, hooked)
            nsol += len(lp)
            for asg in random.Random(J).sample(lp, min(len(lp), 20)):
                if hooked:
                    f1 = {}; f2 = []
                    for h, l in zip(hubs, asg):
                        if h == J+1 and h in f1: pass
                    # hubs list has J+1 twice (once from H, once appended)
                    f1 = {}; f2 = []
                    for h, l in zip(hubs, asg):
                        if h == J+1: f2.append(l)
                        else: f1[h] = l
                    assert pair_conditions_B(J, e, f1, f2)
                    for M in (2,3,4,5):
                        r = check_placement(build_B(J, M, e, f1, f2), J, M); assert r is None, (J,M,r)
                        tested += 1
                    # M=1 must fail (shape)
                else:
                    f = dict(zip(hubs, asg))
                    assert pair_conditions_A(J, e, f)
                    for M in (1,2,3,4):
                        r = check_placement(build_A(J, M, e, f), J, M); assert r is None, (J,M,r)
                        tested += 1
        print("hooked" if hooked else "layered", "J=%d slot pairings %d, leaf pairings %d, trees tested %d" % (J, len(sp), nsol, tested), flush=True)
