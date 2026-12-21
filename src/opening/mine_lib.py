# mine.py OPFILE [SMIN SMAX]: live fraction by s, and P(live | feature) for the opening features, plus for each feature
# the number of live rows WITHOUT it (0 = necessary condition) and dead rows WITH it (0 = sufficient).
import sys
from collections import defaultdict
from feat import *

def features(line, ti):
    m = len(line); S = set(line); dem = demands(line, ti); ports, nsg = t2slots(line, ti.adj)
    seq = [dem[v] for v in line]; mx = max(seq); ends = (line[0], line[-1])
    F = {}
    F['centre'] = bool(S & ti.centre); F['centroid'] = bool(S & ti.centroid)
    F['maxdeg'] = bool(S & ti.maxdeg); F['diamend'] = bool(S & ti.diamend)
    F['maxdem_end'] = mx > 0 and (seq[0] == mx or seq[-1] == mx)
    F['endport'] = seq[0] > 0 or seq[-1] > 0
    F['maxdem_port'] = any(dem[line[i]] == mx and i in ports for i in range(m)) if mx > 0 else True
    F['all_waiting_ported'] = all(i in ports for i in range(m) if seq[i] > 0)
    F['some_waiting_ported'] = any(i in ports for i in range(m) if seq[i] > 0)
    nz = [x for x in seq]
    F['dem_monotone'] = all(nz[i] <= nz[i + 1] for i in range(m - 1)) or all(nz[i] >= nz[i + 1] for i in range(m - 1))
    # unimodal valley (largest at ends, smallest inside)
    k = seq.index(min(seq)); F['dem_valley'] = all(seq[i] >= seq[i + 1] for i in range(k)) and all(seq[i] <= seq[i + 1] for i in range(k, m - 1))
    F['bigcomp_end'] = False
    # the largest single hanging component attached at an end dot
    best = (0, None)
    for v in line:
        for y in ti.adj[v]:
            if y not in S and ti.sub(y, v) > best[0]: best = (ti.sub(y, v), v)
    F['bigcomp_end'] = best[1] in ends if best[1] is not None else True
    F['centroid_end'] = bool(set(ends) & ti.centroid)
    F['maxdeg_end'] = bool(set(ends) & ti.maxdeg)
    F['maxdeg_ported'] = any(line[i] in ti.maxdeg and i in ports for i in range(m))
    W = [i for i in range(m) if seq[i] > 0]
    F['one_waiting'] = len(W) == 1
    F['no_inner_only'] = not (len(W) >= 1 and all(0 < i < m - 1 for i in W))   # not: every waiting dot is inner
    F['maxdem_end_or_port'] = F['maxdem_end'] or F['maxdem_port']
    F['ext_hint'] = None
    return F

