# family_q2.py -- explicit core data for A = 4, q = 2 (both core leaves on the hub's side), every odd J >= 5.
# Stem j = 0..J-1 (k = (J-1)/2):
#   u1 = J-1-j, b2 = 2j+1, u3 = 2J-1-j, b4 = J+1+2j, delta = 3J-j
#   co-lengths  u1 = J-1-j, u1+b2 = J+j, b2+u3 = 2J+j, u3+b4 = 3J+j      (four full layers)
#   one "odd" leaf (odd coordinate, odd length) and one "even" leaf (even coordinate, even length),
#   except for J = 3 mod 4, where hub j = k has two even leaves and hub j = k+1 two odd leaves.
# The even leaves are twice a leaf pairing on [1,2J] with hubs [k+1,3k+1] (halved hub (b4)/2 = k+1+j):
#   J = 1 mod 4: Family 1 of Theorem 20.8 (README §20);  J = 3 mod 4: the reverse-hooked table below.

def family1_leaf(J):
    """Theorem 20.8, Family 1 (J = 4s+1, k = 2s): hub -> leaf on [1,2J], hubs [k+1,3k+1], lengths 1..J once."""
    s = (J - 1) // 4; k = 2 * s; L = {}
    for j in range(1, s + 1): L[k + j] = [k + 1 - j]                 # A: odd 1..k-1
    L[k + s + 1] = [3 * k + 2 + s]                                   # B: J
    for j in range(1, s + 1): L[k + s + 1 + j] = [s + 1 - j]         # C: even k+2..2k
    L[2 * k + 2] = [3 * k + 2]                                       # D: k
    for j in range(1, s + 1): L[2 * k + 2 + j] = [4 * k + 3 - j]     # E: odd k+1..2k-1
    for j in range(1, s): L[2 * k + s + 2 + j] = [3 * k + 2 + s - j] # F: even 2..k-2
    return L

def rev_hook_leaf(J):
    """J = 4s+3, k = 2s+1: hubs [k+1,3k+1], leaves [1,2J] minus hubs, lengths 1..J once;
    hub 2k+1 = J has two leaves, hub 2k+2 = J+1 has none, every other hub one."""
    k = (J - 1) // 2; s = (k - 1) // 2; L = {}
    for h in range(k + 1, k + s + 2): L[h] = [2*k + 1 - h]           # A: leaves [s+1,2s+1], lengths odd 1..k
    L[k + s + 2] = [3*k + s + 3]                                    # B: length 2k+1 = J
    for h in range(k + s + 3, 2*k + 1): L[h] = [2*k + 2 - h]         # C: leaves [2,s], lengths even k+3..2k-2
    L[2*k + 1] = [1, 3*k + 2]                                       # D: lengths 2k and k+1
    L[2*k + 2] = []
    for h in range(2*k + 3, 2*k + s + 3): L[h] = [6*k + 5 - h]       # E: leaves [3k+s+4,4k+2], odd k+2..2k-1
    for h in range(2*k + s + 3, 3*k + 2): L[h] = [6*k + 4 - h]       # G: leaves [3k+3,3k+s+2], even 2..k-1
    return L

def odd_leaves(J, j):
    """odd-coordinate leaves of hub j (coordinates 2J+1+2t)."""
    k = (J - 1) // 2
    if J % 4 == 1:
        t = [2*j] if j <= k else [2*j - J]          # lengths J+2j (j <= k), 2j-J (j > k): all odd 1..2J-1, upward
    else:
        if j < k: t = [2*j + 1]                     # lengths J+2+2j: odd J+2..2J-1
        elif j == k: t = []
        elif j == k + 1: t = [0, 2]                 # lengths -1 (leaf just below) and 3
        else: t = [2*(j - k)]                       # lengths 2j-2k+1: odd 5..J
    return [2*J + 1 + 2*x for x in t]

def core(J):
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    E = family1_leaf(J) if J % 4 == 1 else rev_hook_leaf(J)
    out = []
    for j in range(J):
        u1, b2, u3, b4, d = J - 1 - j, 2*j + 1, 2*J - 1 - j, J + 1 + 2*j, 3*J - j
        leaves = odd_leaves(J, j) + [2*f for f in E[k + 1 + j]]
        assert len(leaves) == 2
        out.append(([u1, b2, u3, b4], [(True, x) for x in leaves], d))
    return out

if __name__ == "__main__":
    import sys
    for J in range(5, int(sys.argv[1]) + 1, 2):
        for st in core(J):
            print(J, st)
