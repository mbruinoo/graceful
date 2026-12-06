"""Own checker (referee DD). A placement of B(M_1..M_J) with centre 0 is a list of
stems (mid, hub, [leaves]).  check() returns None if fine, else a string reason."""
def check(stems, sizes=None, require_growth=True):
    J = len(stems)
    labs = [0]; edges = []
    for mid, hub, lv in stems:
        labs += [mid, hub] + list(lv)
        edges.append((0, mid)); edges.append((mid, hub))
        for l in lv: edges.append((hub, l))
    m = len(edges)
    if sorted(labs) != list(range(m + 1)):
        return "labels not 0..m once"
    lens = sorted(abs(a - b) for a, b in edges)
    if lens != list(range(1, m + 1)):
        return "lengths not 1..m once"
    if sizes is not None:
        if sorted(len(lv) for _, _, lv in stems) != sorted(sizes):
            return "hub sizes differ"
    if require_growth:
        es = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
        used = set(es[0])
        for a, b in es[1:]:
            if (a in used) + (b in used) != 1:
                return "growth fails at edge %s len %d" % ((a, b), abs(a - b))
            used.add(a); used.add(b)
    return None

def check_paths(stems, sizes=None, A=None, require_growth=True):
    """stems: list of (path [w1..wA], leaves). centre label 0."""
    labs=[0]; edges=[]
    for path, lv in stems:
        if A is not None and len(path)!=A: return "path length"
        prev=0
        for w in path:
            labs.append(w); edges.append((prev,w)); prev=w
        for l in lv:
            labs.append(l); edges.append((prev,l))
    m=len(edges)
    if sorted(labs)!=list(range(m+1)): return "labels not 0..m once"
    if sorted(abs(a-b) for a,b in edges)!=list(range(1,m+1)): return "lengths not 1..m once"
    if sizes is not None and sorted(len(lv) for _,lv in stems)!=sorted(sizes): return "hub sizes differ"
    if require_growth:
        es=sorted(edges,key=lambda e:-abs(e[0]-e[1]))
        used=set(es[0])
        for a,b in es[1:]:
            if (a in used)+(b in used)!=1: return "growth fails at %s"%((a,b),)
            used.add(a); used.add(b)
    return None
