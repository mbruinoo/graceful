# describe.py: print a linear family (K = K0 + 2i) in landmark coordinates  x = (a/2)K + b.
#   long blocks: source / target intervals and mirror sum sigma = u + v;
#   constant blocks: every arc u -> v with its landmark form.     usage: python3 describe.py FAMILY.json
import sys, json
from fractions import Fraction as Fr

F = json.load(open(sys.argv[1])); K0, D = F["K0"], F["D"]


def form(c, a):                       # value c + a*i at K = K0 + D*i  ->  (a/D) K + (c - (a/D) K0)
    al = Fr(a, D); be = c - al * K0
    s = "" if al == 0 else ("K" if al == 1 else f"{al}K")
    if be == 0 and s: return s
    return f"{s}{'+' if be > 0 and s else ''}{be}" if s else f"{be}"


L = [b for b in F["blocks"] if b[6] > 0]; S = [b for b in F["blocks"] if b[6] == 0]
print(f"{len(L)} growing blocks, {len(S)} constant blocks ({sum(b[3] for b in S)} arcs)")
print("| part | sources | targets | mirror sum u+v | displacements |")
print("|---|---|---|---|---|")
for p, s, v, n, a_s, a_v, a_n in sorted(L, key=lambda b: b[1]):
    se = (s + n - 1, a_s + a_n); ve = (v + n - 1, a_v + a_n)
    dlo = (v - s - n + 1, a_v - a_s - a_n); dhi = (v - s + n - 1, a_v - a_s + a_n)
    print(f"| {p} | [{form(s, a_s)}, {form(*se)}] | [{form(v, a_v)}, {form(*ve)}] | {form(s + v + n - 1, a_s + a_v + a_n)} | {form(*dlo)} .. {form(*dhi)} (step 2) |")
print()
print("| part | u | v | d = v-u |")
print("|---|---|---|---|")
arcs = []
for p, s, v, n, a_s, a_v, a_n in S:
    for j in range(n): arcs.append((p, (s + j, a_s), (v + n - 1 - j, a_v)))
for p, u, v in sorted(arcs, key=lambda t: (t[1][1], t[1][0])):
    print(f"| {p} | {form(*u)} | {form(*v)} | {form((v[0] - u[0]), v[1] - u[1])} |")
