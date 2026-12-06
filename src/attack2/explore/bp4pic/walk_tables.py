# walk_tables.py: print, for a linear family (K = K0 + 2i), each of the five index sets
# U, V_o, V_e, D_o, D_e as the ordered chain of pieces that tile it, in landmark form (a/2)K + b.
# A reader checks by eye that each piece starts one step after the previous one ends.
#   usage: python3 walk_tables.py FAMILY.json
import sys, json
from fractions import Fraction as Fr
from cert import sets_sym

F = json.load(open(sys.argv[1])); K0, D = F["K0"], F["D"]
L = sorted([b for b in F["blocks"] if b[6] > 0], key=lambda b: b[1])
name = {tuple(b): "ABCDEFGH"[j] for j, b in enumerate(L)}
for b in F["blocks"]:
    if tuple(b) not in name: name[tuple(b)] = "r"


def form(x):
    c, a = x; al = Fr(a, D); be = c - al * K0
    s = "" if al == 0 else ("K" if al == 1 else ("-K" if al == -1 else f"{al}K"))
    if not s: return f"{be}"
    return s if be == 0 else f"{s}{'+' if be > 0 else ''}{be}"


S = sets_sym(K0, D)
pcs = {k: [] for k in S}
for b in F["blocks"]:
    p, s, v, n, a_s, a_v, a_n = b; nm = name[tuple(b)]
    pcs["U"].append(((s, a_s), (n, a_n), 1, nm)); pcs["V" + p].append(((v, a_v), (n, a_n), 1, nm))
    pcs["D" + p].append(((v - s - n + 1, a_v - a_s - a_n), (n, a_n), 2, nm))
for k in ("U", "Vo", "Ve", "Do", "De"):
    print(f"\n{k}:")
    used = set()
    for a, b_, st in S[k]:
        cur = a; end = (b_[0] + st, b_[1]); line = []
        while cur != end:
            j = [j for j, (s0, ln, sp, nm) in enumerate(pcs[k]) if j not in used and s0 == cur and sp == st]
            assert len(j) == 1, (k, cur); j = j[0]; used.add(j)
            s0, ln, sp, nm = pcs[k][j]; last = (s0[0] + sp * (ln[0] - 1), s0[1] + sp * ln[1])
            line.append(f"{nm}({form(s0)})" if (ln[0], ln[1]) == (1, 0) else f"{nm}[{form(s0)}..{form(last)}]")
            cur = (cur[0] + sp * ln[0], cur[1] + sp * ln[1])
        print(f"  [{form(a)} .. {form(b_)}] step {st}:  " + "  ".join(line))
    assert len(used) == len(pcs[k])
print("\nall pieces used exactly once: True")
