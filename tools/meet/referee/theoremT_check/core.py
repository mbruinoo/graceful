"""Referee A's own reading of Theorem T, sections 3 and 4, written from the page (three.py not opened).
A 'core' is the part of the rest that is not on Q: numbers in coordinates, and its edges."""
import ctypes, random, os
lib = ctypes.CDLL(os.environ.get("MATCH_SO", "./match.so"))

def arr(v):
    return (ctypes.c_int * len(v))(*v)

class Core:
    def __init__(s, m, P=int(os.environ.get("BIGP", "200003")), r=6, rng=None):
        s.m, s.P, s.r = m, P, r
        s.rng = rng or random.Random(1)
        s.tiny, s.mid, s.T = r, 30 * r, int(os.environ.get("BIGT", "600")) * r
        s.M = P + s.T
        s.nums, s.lens, s.U = [], [], 1
        s.log = []
    def w(s, i):                       # node i of Q counted from q
        return -(i // 2) if i % 2 == 0 else s.M + (i + 1) // 2
    def node(s, parent, x, why=""):    # x a number in coordinates
        s.nums.append(x)
        s.lens.append(abs(x - parent))
        s.log.append((parent, x, why))
        return x
    def pile(s, parent, g, why=""):    # a pile node
        return s.node(parent, g, "pile " + why)
    def md(s, x):
        return x % s.P
    def free(s):
        return s.rng.randrange(2000 + s.T, s.P - 2000 - s.T)
    def t(s):                          # a tiny number, each one new
        return s.rng.randrange(s.tiny, 3 * s.tiny)
    def l(s):
        return s.rng.randrange(s.mid, s.mid + 3 * s.tiny)
    def owed(s, h, par, n):            # n more nodes; the class of h is owed at node par
        style = getattr(s, "style", None) or s.rng.choice(["mixed", "minus"])
        if style == "minus":                     # one node at a time, 2h-1
            for _ in range(n):
                par = s.node(par, s.md(2 * h - 1)); h = par
            return par
        while n >= 3:
            x = s.free()
            par = s.node(par, x); par = s.node(par, s.md(x - h)); par = s.node(par, s.md(2 * x - h))
            h = par; n -= 3
        for _ in range(n):
            par = s.node(par, s.md(2 * h + s.rng.choice([0, 0, 1, -1])))
            h = par
        return par
    def start(s, g, firsts, n):        # first numbers given, then owed
        par = g
        for x in firsts[:n]:
            par = s.node(par, x)
        if n > len(firsts):
            par = s.owed(par, par, n - len(firsts))
        return par
    def small(s, g, n):                # "paid by small": returns the last node
        if n == 0:
            return g
        if n == 1:
            return s.node(g, s.rng.choice([s.t(), s.t() + 7 * s.tiny, s.free()]))
        x = s.free()
        par = s.node(g, x)
        par = s.node(par, x + s.rng.choice([1, 2, -1, 3, -2, s.t(), -s.t(), s.l(), -s.l()]))
        return s.owed(par, par, n - 2)

    def feasible(s):
        used = s.nums
        if len(set(used)) != len(used):
            return "clash-num"
        if len(set(s.lens)) != len(s.lens):
            return "clash-len"
        cnt = (ctypes.c_int * 3)()
        s.outlen = (ctypes.c_int * (s.M + 1))() if getattr(s, "keep", False) else None
        s.outpile = (ctypes.c_int * (s.M + 1))() if getattr(s, "keep", False) else None
        res = lib.solve(s.M, 3, arr([0, s.P, s.U]), arr([0, 1, 1000]),
                        len(used), arr(used), len(s.lens), arr(s.lens), cnt, s.outlen, s.outpile)
        s.count = list(cnt)
        if res < 0:
            return "range" if res == -1 else "len-range"
        if res > 0:
            return "no-matching(%d)" % res
        if cnt[2] > 12 * s.T or cnt[1] > 12 * s.T:
            return "too-many-forced u=%d p=%d" % (cnt[2], cnt[1])
        return "ok"

# ---- section 4: rows.  s is a node index on Q (from q); n inner nodes. ----
def kind(i):
    return "q" if i == 0 else ("low" if i % 2 == 0 else "top")

def p_rows(i, n):
    k = kind(i)
    out = []
    if k == "q" and n == 0: out.append("P1")
    if k == "top" and n >= 1: out.append("P2")
    if k in ("q", "low") and n >= 2: out.append("P3")
    if k in ("q", "low") and n == 1: out += ["P4", "P6"]
    if k == "top" and n == 0: out.append("P5")
    return out

def do_p(c, row, i, n):
    g, P = c.w(i), c.P
    if row in ("P1", "P5"):
        return c.pile(g, P, "p")
    if row == "P2":
        last = c.start(g, [g - P - c.t()], n)
    elif row == "P3":
        t, l = c.t(), c.l(); last = c.start(g, [P + l + t, l], n)
    elif row == "P4":
        t, l = c.t(), c.l(); last = c.node(g, P + l + t); c.node(last, l, "branch e")
    elif row == "P6":
        last = c.node(g, P - c.t())
    return c.pile(last, P, "p")

def u_rows(i, n):
    k = kind(i)
    if k == "top": return ["U1"]
    if k == "q" and n == 0: return ["U4"]
    if n == 1: return ["U2"]
    if n >= 2: return ["U3"]
    return []

def do_u(c, row, i, n):
    g, P = c.w(i), c.P
    if row == "U4":
        c.U = P + 1; return c.pile(g, c.U, "u")
    if row == "U1":
        last = c.start(g, [g - P - c.t()], n) if n else g
    elif row == "U2":
        last = c.node(g, P + c.t())
    elif row == "U3":
        t, l = c.t(), c.l(); last = c.start(g, [P + l + t, l], n)
    return c.pile(last, 1, "u")
