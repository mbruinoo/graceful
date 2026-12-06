# ascii.py: two-row picture of one member of a family.  Row "src" puts at every source u the
# letter of the block its arc belongs to; row "tgt" puts the same letter at the arc's target v.
# Growing blocks are lettered A..H in source order (A/B = quarter 1 left/right half, ...);
# repair arcs are '*' (o-part) or '+' (e-part); '.' = not a source / target.
#   usage: python3 ascii.py FAMILY.json K
import sys, json
F = json.load(open(sys.argv[1])); K = int(sys.argv[2]); i = (K - F["K0"]) // F["D"]
N = 4 * K + 3; src = ["."] * N; tgt = ["."] * N
L = sorted([b for b in F["blocks"] if b[6] > 0], key=lambda b: b[1] + b[4] * i)
lab = {tuple(b): "ABCDEFGH"[j] for j, b in enumerate(L)}
for b in F["blocks"]:
    p, s, v, n, a_s, a_v, a_n = b; s, v, n = s + a_s * i, v + a_v * i, n + a_n * i
    c = lab.get(tuple(b), "*" if p == "o" else "+")
    for j in range(n):
        src[s + j] = c; tgt[v + n - 1 - j] = c if c in "ABCDEFGH" else c
ruler = "".join("|" if x % K == 0 else ("'" if (2 * x) % K in (0, 1) and x % K else " ") for x in range(N))
print("K =", K, " (| = multiples of K, ' = odd multiples of K/2)")
print("     " + ruler); print("src  " + "".join(src)); print("tgt  " + "".join(tgt))
print("part " + "".join("o" if c in "CDEF*" else ("e" if c in "ABGH+" else ".") for c in tgt))
