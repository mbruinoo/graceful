"""(B): no large tree avoids the listed pieces.

Root any tree anywhere and use only pieces whose taken branches point away from the root
(fewer pieces than really apply, so this is on the safe side). Grow, child by child, every
rooted tree containing none of them, remembering only what can matter later ('kinds').
If the sizes of such trees are bounded, every bigger tree contains a listed piece."""
import sys, time, itertools
from common import load, parse_forest, canon, size

CAP = 2000           # sizes reaching this count as unbounded
BAD = -1             # a complete listed piece

class Closer:
    def __init__(self, lines, verbose=False):
        self.verbose = verbose
        specs = {}          # (colour, forest, fullok) -> id
        forests = set()
        cutlists = set()    # sorted tuple of (colour, forest, needfull), both global colourings
        for d in lines:
            need = {j for j, _ in d.get('repair', {}).values()}
            cs = [(c[0], tuple(sorted(canon(b) for b in parse_forest(c[1]))), 1 if i in need else 0)
                  for i, c in enumerate(d['cuts'])]
            for _, f, _ in cs:
                forests.add(f)
            for flip in (0, 1):
                cutlists.add(tuple(sorted((c ^ flip, f, nf) for c, f, nf in cs)))
        self.forests = forests
        self.S = max(size(b) for f in forests for b in f)     # biggest branch in any piece
        # all sub-multisets of needed forests
        self.sub = set()
        for f in forests:
            for r in range(len(f) + 1):
                for c in itertools.combinations(f, r):
                    self.sub.add(tuple(c))
        self.cutlists = cutlists
        # (colour, forest) pairs for which some line cares whether the cut is full
        self.cares = {(c, f) for l in cutlists for c, f, nf in l if nf}
        self.by_len = {}
        for c in cutlists:
            self.by_len.setdefault(len(c), []).append(c)
        # partials: multisets of (colour, forest, fullok) that fit strictly inside some line
        self.partials = [()]
        self.pid = {(): 0}
        self.merge_c = {}
        self.mm_c = {}
        self.flip_c = {}

    # ---- partial pieces -------------------------------------------------
    @staticmethod
    def fits(q, line):
        """can the cuts q be matched injectively into line's cuts?"""
        for perm in itertools.permutations(range(len(line)), len(q)):
            if all(line[j][0] == c and line[j][1] == f and ok >= line[j][2]
                   for (c, f, ok), j in zip(q, perm)):
                return True
        return False

    def lookup(self, q):
        """id of the multiset q, BAD if it is a whole listed piece, None if useless."""
        if len(q) == 0:
            return 0
        q = tuple(sorted((c, f, ok if (c, f) in self.cares else 0) for c, f, ok in q))
        if q in self.pid:
            return self.pid[q]
        if any(self.fits(q, l) for l in self.by_len.get(len(q), ())):
            return BAD
        if len(q) < 3 and any(self.fits(q, l) for n, ls in self.by_len.items() if n > len(q) for l in ls):
            self.pid[q] = len(self.partials)
            self.partials.append(q)
            return self.pid[q]
        return None

    def merge(self, a, b):
        key = (a, b) if a <= b else (b, a)
        r = self.merge_c.get(key, 0.5)
        if r == 0.5:
            q = tuple(sorted(self.partials[a] + self.partials[b]))
            r = None if len(q) > 3 else self.lookup(q)
            self.merge_c[key] = r
        return r

    @staticmethod
    def bits(m):
        while m:
            low = m & -m
            yield low.bit_length() - 1
            m ^= low

    def mergemask(self, A, B):
        key = (A, B)
        r = self.mm_c.get(key)
        if r is None:
            r = 0
            for a in self.bits(A):
                for b in self.bits(B):
                    x = self.merge(a, b)
                    if x == BAD:
                        r = BAD
                        break
                    if x is not None:
                        r |= 1 << x
                if r == BAD:
                    break
            self.mm_c[key] = r
        return r

    def flip(self, mask):
        """a child's partials seen from its parent: colours change"""
        r = self.flip_c.get(mask)
        if r is None:
            r = 0
            for a in self.bits(mask):
                q = tuple(sorted((c ^ 1, f, ok) for c, f, ok in self.partials[a]))
                x = self.lookup(q)
                assert x != BAD and x is not None   # line set is closed under colour swap
                r |= 1 << x
            self.flip_c[mask] = r
        return r

    # ---- accumulator: a node with some of its children ------------------
    # state = (shape or None if too big, tuple of ((taken, skipped 0/1/2), mask of partials))
    # taken = shapes of children taken so far by a cut at this node.
    def add(self, state, kind):
        shape, entries = state
        kshape, kmask = kind          # kmask already seen from the parent
        newshape = None
        if shape is not None and kshape is not None and 1 + sum(map(size, shape)) + size(kshape) <= self.S:
            newshape = tuple(sorted(shape + (kshape,)))
        out = {}
        for (g, s), mask in entries:
            m = self.mergemask(mask, kmask)          # child not taken
            if m == BAD:
                return None                          # children's cuts alone make a piece
            key = (g, min(2, s + 1))
            out[key] = out.get(key, 0) | m
            if kshape is not None:                   # child taken
                g2 = tuple(sorted(g + (kshape,)))
                if g2 in self.sub:
                    out[(g2, s)] = out.get((g2, s), 0) | mask
        return (newshape, tuple(sorted(out.items())))

    def finish(self, state, root):
        """mask of partials of the finished rooted tree, or BAD if it contains a piece.
        A cut at this node is 'full' if exactly one neighbour is kept: not the root,
        all children taken; the root, all children but one."""
        shape, entries = state
        res = 0
        for (g, s), mask in entries:
            if not g:
                res |= mask
            elif g in self.forests:
                ok = 1 if s == (1 if root else 0) else 0
                x = self.lookup(((0, g, ok),))
                if x == BAD:
                    return BAD           # mask is nonempty: the one-node piece is in the tree
                if x is None:
                    continue
                m = self.mergemask(mask, 1 << x)
                if m == BAD:
                    return BAD
                res |= m
        return res

    def close(self):
        t0 = time.time()
        init = (() , ((((), 0), 1),))
        states, sid = [init], {init: 0}
        kinds, kid = [], {}
        trans = []        # (state, kind, newstate)
        fin = {}          # state -> kind
        i = 0             # states finished
        done = []         # per state: number of kinds already added to it
        while True:
            progressed = False
            while i < len(states):
                st = states[i]
                m = self.finish(st, False)
                if m != BAD:
                    shape = st[0]
                    if shape is not None and 1 + sum(map(size, shape)) > self.S:
                        shape = None
                    k = (shape, self.flip(m))
                    if k not in kid:
                        kid[k] = len(kinds)
                        kinds.append(k)
                    fin[i] = kid[k]
                done.append(0)
                i += 1
                progressed = True
            last = time.time()
            for s in range(len(states)):
                nk = len(kinds)
                while done[s] < nk:
                    j = done[s]
                    done[s] += 1
                    progressed = True
                    new = self.add(states[s], kinds[j])
                    if new is None:
                        continue
                    t = sid.get(new)
                    if t is None:
                        t = sid[new] = len(states)
                        states.append(new)
                    trans.append((s, j, t))
            if self.verbose:
                print('  states %d kinds %d transitions %d partials %d  %.0fs'
                      % (len(states), len(kinds), len(trans), len(self.partials), time.time() - t0), flush=True)
            if len(states) > 400000 or len(trans) > 30_000_000:
                raise RuntimeError('closure too large')
            if not progressed:
                break
        self.states, self.kinds, self.trans, self.fin = states, kinds, trans, fin

    def sizes(self):
        """largest number of nodes (capped) for each state and kind, with a witness."""
        ns = len(self.states)
        val = [0] * ns
        val[0] = 1
        kval = [0] * len(self.kinds)
        how = [None] * ns          # (previous witness, child witness)
        wit = [None] * ns
        wit[0] = ()                # witness = tuple of child witnesses
        kwit = [None] * len(self.kinds)
        rounds = 0
        changed = True
        while changed:
            changed = False
            rounds += 1
            for s, k in self.fin.items():
                if val[s] > kval[k]:
                    kval[k] = val[s]
                    kwit[k] = wit[s]
                    changed = True
            for s, k, t in self.trans:
                if val[s] and kval[k]:
                    v = min(CAP, val[s] + kval[k])
                    if v > val[t]:
                        val[t] = v
                        wit[t] = wit[s] + (kwit[k],) if v < CAP else wit[s]
                        changed = True
        self.val, self.kval, self.wit = val, kval, wit

def run(k, lines, verbose=False, label=''):
    c = Closer(lines, verbose)
    c.close()
    c.sizes()
    inf = [j for j, v in enumerate(c.kval) if v >= CAP]
    rootbad = [(c.val[s], s) for s in range(len(c.states)) if c.finish(c.states[s], True) != BAD]
    top, ts = max(rootbad)
    print('(B) k=%s%s: biggest branch %d, %d accumulator states, %d kinds, %d unbounded; largest rooted non-root kind %d nodes'
          % (k, label, c.S, len(c.states), len(c.kinds), len(inf), max(c.kval)))
    if top >= CAP:
        print('(B) k=%s%s: FAILS - piece-free (downward) rooted trees of unbounded size exist' % (k, label))
        return None, c
    N = top - 1
    print('(B) k=%s%s: CLOSES - every tree with more than N=%d edges contains a listed piece' % (k, label, N))
    c.extremal = [c.wit[s] for v, s in rootbad if v == top]
    return N, c

if __name__ == '__main__':
    k = int(sys.argv[1])
    N, _ = run(k, load(sys.argv[2]), verbose='-v' in sys.argv)
    sys.exit(0 if N is not None else 1)
