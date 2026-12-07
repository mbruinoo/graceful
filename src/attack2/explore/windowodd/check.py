"""Independent definition checker for top blocks (written for windowodd).
A leg is (inner, outer).  Valid top block of k legs of length 2 at offset m iff
  (1) exactly k legs;
  (2) the 2k labels inner, outer are exactly m+1..m+2k, each once;
  (3) the k outers and the k differences d = |inner - outer| are the same set
      (equivalently: the 2k numbers inner and d are exactly m+1..m+2k once each);
  (4) d < inner for every leg."""

def is_top_block(m, k, legs):
    if len(legs) != k:
        return False, 'leg count'
    lab = [0] * (2*k)
    for inner, outer in legs:
        for z in (inner, outer):
            if not (m+1 <= z <= m+2*k): return False, f'label {z} out of range'
            if lab[z-m-1]: return False, f'label {z} repeated'
            lab[z-m-1] = 1
    seen = [0] * (2*k)
    for inner, outer in legs:
        d = abs(inner - outer)
        for z in (inner, d):
            if not (m+1 <= z <= m+2*k): return False, f'inner/d {z} out of range'
            if seen[z-m-1]: return False, f'inner/d {z} repeated'
            seen[z-m-1] = 1
        if not d < inner: return False, f'd {d} >= inner {inner}'
    return True, 'ok'
