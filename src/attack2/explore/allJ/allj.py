# Centre-0 growth placements of S(J,2,M) for every J >= 4 (J != 6; J = 2,3 mod 4 need M >= 2),
# built from a "hub set" H with two pairings (see the allJ hand-back report, 5 Dec 2026):
#   slot pairing  : hub h -> slot e in [J+1,2J], differences e-h = 1..J once;
#   leaf pairing  : hub h -> first leaf(s) f in [1,2J] \ H, |f-h| = 1..J once.
# Output: list of stems (mid, hub, [leaves]); centre at 0; labels 0..m, m = J(M+2).

def layered(J, M, slot, leaf):
    """B=1 layered rule (J = 0,1 mod 4). slot: {h: e}; leaf: {h: [f]}."""
    return [(J*M + e, h, list(leaf[h]) + [e + J*t for t in range(1, M)]) for h, e in slot.items()]

def hooked(J, M, slot, leaf):
    """Hooked rule (J = 2,3 mod 4), M >= 2. Hub J has slot J+1 (no low leaf, one extra top leaf);
    hub J+1 has slot 2J (two low leaves, mid lowered to JM+J); every other mid is JM+e+1."""
    assert slot[J] == J+1 and slot[J+1] == 2*J
    st = []
    for h, e in slot.items():
        if h == J:     st.append((J*M + J + 2, h, [e + J*t for t in range(1, M+1)]))
        elif h == J+1: st.append((J*M + J, h, list(leaf[h]) + [e + J*t for t in range(1, M-1)]))
        else:          st.append((J*M + e + 1, h, list(leaf[h]) + [e + J*t for t in range(1, M)]))
    return st

# ---------------- J = 4s+1, k = 2s: H = [k+1, 3k+1] ----------------
def pairs_1mod4(J):
    k = (J-1)//2; s = k//2; assert J == 4*s+1 and s >= 1
    slot = {}
    for i in range(1, J+1):
        if i <= k+1: slot[J-1+i] = J-1+2*i
        else:        slot[i-1] = 2*i-1
    L = {}
    for j in range(1, s+1):   L[k+j] = [k+1-j]                  # A: lengths 1,3,..,k-1
    L[k+s+1] = [4*k+2-s]                                         # B: length J
    for j in range(1, s+1):   L[k+s+1+j] = [s+1-j]              # C: lengths k+2,..,2k
    L[2*k+2] = [3*k+2]                                           # D: length k
    for j in range(1, s+1):   L[2*k+2+j] = [4*k+3-j]            # E: lengths 2k-1,..,k+1
    for j in range(1, s):     L[2*k+2+s+j] = [3*k+2+s-j]        # F: lengths k-2,..,2
    return slot, L

# ---------------- J = 4s, k = 2s: H = [k, 3k] minus {2k} ----------------
def pairs_0mod4(J):
    k = J//2; s = k//2; assert J == 4*s and s >= 1
    slot = {}
    for h in range(k, 2*k):       slot[h] = 4*k - h             # differences 2k,..,2
    for h in range(2*k+1, 3*k+1): slot[h] = 6*k + 1 - h         # differences 2k-1,..,1
    L = {}
    for j in range(1, s+1):   L[k-1+j] = [k-j]                  # A: hubs k..k+s-1, lengths 1,3,..,k-1
    L[k+s] = [3*k+s]                                             # B: length 2k = J
    for j in range(1, s):     L[k+s+j] = [s-j]                  # C: lengths k+2,..,2k-2
    for j in range(1, s+1):   L[2*k+j] = [4*k+1-j]              # D: lengths 2k-1,..,k+1
    for j in range(1, s):     L[2*k+s+j] = [3*k+s-j]            # E: lengths k-2,..,2
    L[3*k] = [2*k]                                               # F: length k
    return slot, L

# ---------------- J = 4s+3, k = 2s+1: H = [k+1, 3k+1] (hooked) ----------------
def pairs_3mod4(J):
    k = (J-1)//2; s = (k-1)//2; assert J == 4*s+3 and s >= 1
    slot = {}
    for h in range(k+1, 2*k+2):   slot[h] = 4*k + 3 - h         # differences J,..,1 (odd)
    for h in range(2*k+2, 3*k+2): slot[h] = 6*k + 4 - h         # differences 2k,..,2 (even)
    L = {}
    for j in range(1, s+2):   L[k+j] = [k-j]                    # A: lengths 2,4,..,k+1
    L[k+s+2] = [3*k+s+3]                                         # B: length J
    for j in range(1, s):     L[k+s+2+j] = [s-j]                # C: lengths k+4,..,2k-1
    L[2*k+2] = [k, 4*k+2]                                        # D: hub J+1, lengths k+2 and 2k
    for j in range(1, s):     L[2*k+2+j] = [4*k+2-j]            # E: lengths 2k-2,..,k+3
    L[2*k+2+s] = [3*k+s+2]                                       # F: length k
    for j in range(1, s+1):   L[2*k+2+s+j] = [3*k+s+2-j]        # G: lengths k-2,..,1
    return slot, L

# ---------------- J = 4r+2, k = 2r+1: H = {k-1} u [k+1, 2k-2] u [2k, 3k] (hooked) ----------------
def slot_2mod4(J):
    k = J//2; r = (k-1)//2; assert J == 4*r+2 and r >= 2
    slot = {k-1: 2*k+2, 2*k: 2*k+1, 2*k+r: 2*k+r+3}
    for h in range(k+1, k+r):         slot[h] = 4*k + 2 - h     # even 2k,..,k+5
    for h in range(k+r, 2*k-1):       slot[h] = 4*k + 1 - h     # odd k+2,..,5
    for h in range(2*k+1, 2*k+r):     slot[h] = 6*k + 1 - h     # odd 2k-1,..,k+4
    for h in range(2*k+r+1, 3*k+1):   slot[h] = 6*k + 2 - h     # even k+1,..,2
    return slot

def pairs_2mod4(J):
    k = J//2; r = (k-1)//2; assert J == 4*r+2 and r >= 2
    L = {k-1: [k-2]}                                             # length 1
    for j in range(1, r):     L[k+j] = [k-2-j]                  # lengths 4,..,2r = k-1 (even)
    L[k+r] = [3*k+r]                                             # length 2k = J
    for j in range(1, r):     L[k+r+j] = [r-j]                  # lengths k+2,..,2k-3 (odd)
    L[2*k+1] = [2*k-1, 4*k-1]                                    # hub J+1: lengths 2 and 2k-2
    for j in range(1, r):     L[2*k+1+j] = [4*k-1-j]            # lengths 2k-4,..,k+1 (even)
    for j in range(1, r):     L[2*k+r+j] = [3*k+r-j]            # lengths k-2,..,3 (odd)
    L[3*k-1] = [k]                                               # length 2k-1
    L[3*k] = [4*k]                                               # length k
    return slot_2mod4(J), L

def placement(J, M):
    if J % 4 == 1: return layered(J, M, *pairs_1mod4(J))
    if J % 4 == 0: return layered(J, M, *pairs_0mod4(J))
    if J % 4 == 3: return hooked(J, M, *pairs_3mod4(J))
    return hooked(J, M, *pairs_2mod4(J))
