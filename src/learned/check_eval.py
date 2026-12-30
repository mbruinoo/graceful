"""the labels of gen's EVAL mode against ../rulebook/disc_check.py (independent, slow). python3 check_eval.py N count"""
import os, sys, random, subprocess
os.environ["STEM"] = os.environ["KIND"] = "1"
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rulebook")
n, count = int(sys.argv[1]), int(sys.argv[2])
src = open(os.path.join(here, "disc_check.py")).read()
src = src[:src.index("def neighbours(t):")].replace("__file__", repr(os.path.join(here, "disc_check.py")))
sys.argv = ["x", "2", str(n)]
exec(src)

def parse_tree(z):
    stack = [[]]
    for ch in z:
        if ch == "(":
            stack.append([])
        else:
            k = stack.pop()
            stack[-1].append(tuple(sorted(k)))
    return stack[0][0]

rng = random.Random(5)
texts, want = [], []
trees = list(rooted(n))
while len(texts) < count:
    # a random walk of legal placements on a random tree
    t = rng.choice(trees)
    used, l, w = {0}, n - 1, [(0, False, t)]
    while w:
        i = rng.randrange(len(w))
        x, shown, what = w[i]
        kids = list(what)
        moves = [(j, y) for j in range(len(kids)) for y in (x - l, x + l) if 0 <= y < n and y not in used and runs(frozenset(range(n)) - used - {y}) <= 3]
        if not moves:
            break
        j, y = rng.choice(moves)
        more = tuple(kids[:j] + kids[j + 1:])
        w = w[:i] + w[i + 1:] + ([(x, True, more)] if more else []) + ([(y, False, kids[j])] if kids[j] else [])
        used, l = used | {y}, l - 1
        if not w:
            break
        sel = rng.choice([-1, rng.randrange(len(w))])
        def s(b):
            return "(" + "".join(sorted(s(c) for c in b)) + ")"
        mask = sum(1 << v for v in used)
        texts.append(f"{l} {mask} {sel} {len(w)} " + " ".join(f"{a} {int(sh)} " + (f"{len(c)} " + " ".join(s(z) for z in c) if sh else f"1 {s(c)}") for a, sh, c in w))
        notes = [(a, sh, tuple(sorted((describe(c, depth) for c in wh), key=repr)) if sh else describe(wh, depth)) for a, sh, wh in w]
        u = frozenset(used)
        if sel < 0:
            v = win(u, l, tuple(sorted(notes, key=repr)))
        else:
            a, sh, what_ = notes[sel]
            rest = tuple(sorted(notes[:sel] + notes[sel + 1:], key=repr))
            v = place(u, l, rest, a, what_) if sh else all(place(u, l, rest, a, k) for k in splits[what_])
        want.append(int(v))
env = dict(os.environ, ANYSTART="1", EVAL="1", SAMPLES="0", SEED="0")
got = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])) if False else ".", "gen"), "2", str(n)], input="\n".join(texts) + "\n", capture_output=True, text=True, env=env, check=True).stdout.split()
bad = sum(int(g) != v for g, v in zip(got, want))
print(f"n {n}: {len(want)} positions, {sum(want)} won, {bad} labels differ, {len(got)} answered")
