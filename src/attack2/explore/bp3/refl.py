# refl.py: search for "reflected quarters" designs.
# A periodic close-decision pattern gives domain classes X (min offset beta_X mod P, gap g_X).
# In a piece reflected onto itself, class X gets shift t = u_X + beta_X - 2b (b its min), so
# images are u_X - P m and u_X + g_X - P m: the image tiling has period P with offsets u_X.
# Shift residues mod 2P are u_X - beta_X.  We need four pieces whose 4c residues are all distinct.
import itertools, sys


def classes(pat):
    """steady state of the decision pattern: list of (beta, gap) per period, P = 2*len(pat)."""
    open_ = [0]; prs = []; x = 0; i = 0; P = 2 * len(pat)
    for step in range(40 * len(pat)):
        x += 1; open_.append(x)            # odd cell (relative)
        x += 1
        d = pat[i % len(pat)]; i += 1
        b = open_.pop(-1 if d == "D" else 0)
        prs.append((b, x))
    tail = prs[-len(pat):]
    return P, sorted(((b % P), l - b) for b, l in tail)


def tilings(P, gaps):
    out = []
    for us in itertools.product(range(P), repeat=len(gaps)):
        cells = [u % P for u in us] + [(u + g) % P for u, g in zip(us, gaps)]
        if sorted(cells) == list(range(P)): out.append(us)
    return out


if __name__ == "__main__":
    for pat in sys.argv[1].split(","):
        P, cl = classes(pat)
        betas = [b for b, g in cl]; gaps = [g for b, g in cl]
        tl = tilings(P, gaps)
        res = []
        for us in tl:
            for lift in itertools.product((0, P), repeat=len(us)):
                r = tuple(sorted((u + lf - b) % (2 * P) for u, lf, b in zip(us, lift, betas)))
                if len(set(r)) == len(r): res.append((r, us, lift))
        rs = {}
        for r, us, lift in res: rs.setdefault(r, (us, lift))
        found = []
        for combo in itertools.combinations(sorted(rs), 4):
            s = set().union(*combo)
            if len(s) == 2 * P: found.append(combo)
        print(pat, "P", P, "classes", cl, "tilings", len(tl), "residue sets", len(rs), "4-covers", len(found))
        for combo in found[:3]: print("   ", [(c, rs[c]) for c in combo])
