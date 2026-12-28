"""python3 -I trees.py ROWS ALPHABET RANDOM PERIODIC [seed]
Whole trees built from the rows by ../../../../tools/meet/referee/work_degree4_claim/build.py (its own joins; each tree is
tested as a graceful labelling with the gap) for RANDOM random and PERIODIC periodic words over ALPHABET, 28 to 2,000 nodes,
without the parity property.  ROWS: one file with all rows; only rows over ALPHABET are read."""
import sys, os, random, tempfile
rows, A, NR, NP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
keep = tempfile.NamedTemporaryFile("w", delete=False, suffix=".rows")
for l in open(rows):                       # a tree row holds own numbers, the first of them the cap's: a block on e + word
    k, a, w, q, g, *f = l.split()
    if set(w) <= set(A): keep.write(l if k == "B" else " ".join(["B", f[0], "e" + w, q, g] + f) + "\n")
keep.close()
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../tools/meet/referee/work_degree4_claim"))
sys.argv = ["build", keep.name, "0", "0", "0", "0", "1", "alpha"]
os.environ['PC'] = '64'
import build
os.unlink(keep.name)
W = dict(zip("0123456789abcde", [3,4,5,6,5,6,7,7,8,9,3,4,5,2,1]))
nodes = lambda w: 1 + sum(W[c] for c in w)
def parity(w):
    x = w[:-1]
    return len(x) % 2 == 1 and len(x) % 4 == 3 and all(c in "e0" for c in x[::2]) and all(c in "ac" for c in x[1::2])
def word(periodic):
    while True:
        target = rnd.randint(28, 2000) if rnd.random() < .15 else rnd.randint(28, 250)
        if periodic:
            p = "".join(rnd.choice(A) for _ in range(rnd.randint(1, 5))); w = p
            while nodes(w) + 1 < target: w += p
        else:
            wt = [rnd.random() ** 3 + .001 for _ in A]; w = ""
            while nodes(w) + 1 < target: w += rnd.choices(A, wt)[0]
        w += "e"
        if 28 <= nodes(w) <= 2000 and not parity(w): return w
built = 0; big = 0; missed = []
for i in range(NR + NP):
    w = word(i >= NR); s = build.label(w, rnd)
    if s is None: missed.append(w)
    else: built += 1; big = max(big, s)
print("alphabet", A, "words", NR + NP, "built and tested", built, "largest", big, "nodes; NOT BUILT", len(missed), *missed[:5])
