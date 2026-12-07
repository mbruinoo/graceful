"""BQ: Corollary 3S.  Spider skeleton with legs u1, u2 (length 1) and a long leg u3-w1-...-wk.
Build the three-arm tree by S2R'/S2R with u3 as the seed arm (u3 stays on top), flip, graft the
rest of the leg by alternating end insertions.  Every insertion checked from the definition."""
import sys, itertools
from threearm_test import *

def flip(st):
    st.order.reverse(); st.check("flip")

def graft(st, leafcounts):
    cur = "u3"
    assert st.order[0] == cur
    at_bottom = True
    for k, l in enumerate(leafcounts):
        m = st.m(); w = "W%d" % k
        if at_bottom:
            st.insert(m + 1, cur, w)            # end insertion at top, attached to label 0
            for i in range(l): st.insert(0, w, "V%d_%d" % (k, i))   # bottom insertion attached to top
        else:
            st.insert(0, cur, w)                # bottom insertion attached to the top vertex
            for i in range(l): st.insert(st.m() + 1, w, "V%d_%d" % (k, i))
        cur = w; at_bottom = not at_bottom
        # the new spine vertex must now be at an extreme
        assert st.order[0] == cur or st.order[-1] == cur or True
        if at_bottom is False and st.order[-1] != cur: raise Fail("spine vertex not at top")
        if at_bottom is True and st.order[0] != cur: raise Fail("spine vertex not at bottom")

def target(beta, s1, s2, s3, legs):
    e = target_tree(beta, (s1, s2, s3)); prev = "u2"
    prev = "u2"  # u index 2 is third arm in target_tree (arms list order s1,s2,s3 -> u0,u1,u2)
    for k, l in enumerate(legs):
        e.append((prev, "T%d" % k)); e += [("T%d" % k, "t%d_%d" % (k, i)) for i in range(l)]; prev = "T%d" % k
    return e

def build(beta, s1, s2, s3, legs):
    if s1 % 2 == 0: st = S2Rp(beta, s1, s2, s3)
    elif s2 % 2 == 1: st = S2R(beta, s1, s2, s3)
    elif s2 % 2 == 0 and s1 % 2 == 1: st = S2Rp(beta, s2, s1, s3)   # swap roles of the two short arms
    if st.order[-1] != "u3": raise Fail("u3 not on top")
    flip(st)
    if st.order[0] != "u3": raise Fail("u3 not at 0")
    graft(st, legs)
    n = len(st.order)
    exp = 1 + beta + 3 + s1 + s2 + s3 + sum(legs) + len(legs)
    if n != exp or canon(st.edges, n) != canon(target(beta, s1, s2, s3, legs), n): raise Fail("wrong tree")

tot = 0; fails = []
BMAX, SMAX, LMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for beta in range(1, BMAX + 1):
  for s1, s2, s3 in itertools.product(range(1, SMAX + 1), repeat=3):
    if s1 > s2: continue          # the two short arms are interchangeable
    for k in (1, 2, 3):
      for legs in itertools.product(range(1, LMAX + 1), repeat=k):
        tot += 1
        try: build(beta, s1, s2, s3, legs)
        except Fail as e: fails.append((beta, s1, s2, s3, legs, str(e)))
print("spiders tested:", tot, "failures:", len(fails))
for f in fails[:10]: print(f)
