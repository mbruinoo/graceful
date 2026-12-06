import sys
sys.path.insert(0,'.')
from chk import check, check_paths
class ConstructionError(Exception): pass

def insert_row(stems, p, c, rho, hubs_by_shift):
    """Lemma 21.2 with k=len(rho): position x (1..k) has image rho[x-1]; its leaf goes to the hub whose
    shift (hub - c) equals rho(x)-x; new leaf label p+rho(x); labels > p shift up by k."""
    k = len(rho)
    assert sorted(rho) == list(range(1, k+1)), "not a permutation"
    new = []
    add = {i: [] for i in range(len(stems))}
    for x in range(1, k+1):
        j = rho[x-1] - x
        key = j
        if key not in hubs_by_shift:
            raise ConstructionError("no hub with shift %d" % j)
        add[hubs_by_shift[key]].append(p + rho[x-1])
    for i, (mid, hub, lv) in enumerate(stems):
        if hub > p: raise ConstructionError("hub above seam")
        if mid <= p: raise ConstructionError("mid below seam")
        up = lambda z: z + k if z > p else z
        new.append((up(mid), hub, [up(l) for l in lv] + add[i]))
    return new

def hubshifts(stems, c):
    d = {}
    for i, (mid, hub, lv) in enumerate(stems):
        d[hub - c] = i
    assert len(d) == len(stems)
    return d
