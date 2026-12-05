# Explicit M = 1 hooked data (slot pairing, leaf pairing) and the resulting legs (mid, hub, leaf).
# Legs: mid J+e(h), hub h, leaf f(h); centre 0.  Proofs: the m1hook hand-back report (5 Dec 2026).

def odd_3mod4(J):
    """J = 4s+3, k = 2s+1, s >= 1.  H = {k, k+1} u [k+3, 3k+1]."""
    k = (J-1)//2; s = (k-1)//2; assert J == 4*s+3 and s >= 1
    e, f = {}, {}
    # slot pairing
    e[k] = 2*k+1                                              # d = k+1
    e[k+1] = 2*k+3                                            # d = k+2
    for h in range(k+3, k+s+4):     e[h] = 4*k+8-h            # d = 2k+2, .., k+3 (even)
    for h in range(k+s+4, 2*k+3):   e[h] = 4*k+6-h            # d = k-1, .., 2 (even)
    for h in range(2*k+3, 2*k+2+s): e[h] = 6*k+5-h            # d = 2k-1, .., k+4 (odd)
    for h in range(2*k+2+s, 2*k+4+s): e[h] = 5*k+6-h          # d = 3, 1
    for h in range(2*k+4+s, 3*k+2): e[h] = 6*k+7-h            # d = k, .., 5 (odd)
    # leaf pairing
    f[k] = k+2                                                # 2
    f[k+1] = 1                                                # k
    for j in range(1, s):           f[k+2+j] = k-j            # 4, .., 2s = k-1
    f[k+s+2] = 3*k+2+s                                        # 2k
    for j in range(1, s+1):         f[k+s+2+j] = k-s+1-j      # k+2, .., 2k-1 (odd)
    f[2*k+2] = 4*k+3                                          # 2k+1
    for j in range(1, s+1):         f[2*k+2+j] = 4*k+2-j      # 2k-2, .., k+1 (even)
    for j in range(1, s+1):         f[2*k+2+s+j] = 4*k+1-s-j  # k-2, .., 1 (odd)
    return e, f

def even_2mod4(J):
    """J = 4r+2, k = 2r+1 = J/2, r >= 1 (J >= 6).  H = {1, k} u [k+3, 3k]."""
    k = J//2; r = (k-1)//2; assert J == 4*r+2 and r >= 1
    e, f = {}, {}
    # slot pairing (same for both classes mod 8)
    e[1] = 2*k                                                # d = 2k-1
    e[k] = 3*k+1                                              # d = 2k+1
    for h in range(k+3, 2*k+2):     e[h] = 4*k+3-h            # d = 2k-3, .., 1 (odd)
    for h in range(2*k+2, 3*k+1):   e[h] = 6*k+2-h            # d = 2k-2, .., 2 (even)
    # leaf pairing
    f[1] = k+1                                                # k
    f[k] = k+2                                                # 2
    if r % 2 == 0:                  # J = 2 mod 8, r = 2q
        q = r//2
        for j in range(1, r):       f[k+2+j] = k-j            # 4, .., 2r = k-1 (even)
        f[k+r+2] = 3*k+r+2                                    # 2k
        for j in range(1, r+1):     f[k+r+2+j] = k-r+1-j      # k+2, .., 2k-1 (odd)
        for m in range(q):
            f[2*k+2+2*m] = 4*k-2-2*m                          # 2k-4, 2k-8, .., k+1
            f[2*k+3+2*m] = 4*k+1-2*m                          # 2k-2, 2k-6, .., k+3
    else:                           # J = 6 mod 8, r = 2t+1
        t = (r-1)//2
        for j in range(1, 3*t+1):   f[k+2+j] = k-j            # 4, .., 6t+2 (even)
        f[k+3*t+3] = 3*k+3*t+3                                # 2k
        for j in range(1, t+1):     f[k+3*t+3+j] = t+2-j      # k+2t+3, .., k+4t+1 (odd)
        f[2*k+1] = 3*k+2*t+2                                  # k+2t+1 = k+r
        for j in range(1, t):       f[2*k+1+j] = 4*k-j        # 2k-3, .., 2k+1-2t (odd)
        f[2*k+t+1] = t+2                                      # 2k-1
        for j in range(1, t+1):     f[2*k+t+1+j] = 4*k-t-j    # 2k-2t-3, .., 2k-4t-1 (odd)
        f[2*k+2*t+2] = 4*k+1                                  # 2k-2t-1
    for i in range(r):              f[3*k-i] = 3*k+1+i        # 1, 3, .., 2r-1 = k-2 (odd)
    return e, f

def legs(J, e, f):
    assert set(e) == set(f)
    return [(J + e[h], h, f[h]) for h in sorted(e)]
