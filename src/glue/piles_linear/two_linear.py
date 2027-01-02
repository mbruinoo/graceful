#!/usr/bin/env python3
"""notes/zero_piles_linear.md, section 6: two big piles whose size is a fixed multiple of the rest.
Uses ../many_piles/build.py (Theorem P carried out; that file is not changed) with three changes made here:
  C is a constant, not a multiple of the rest;  three bare nodes of the arm in a row get x, x-h, 2x-h (one free number), so the fixed
  numbers do not double along the arm;  what depends on a free number is placed together with it;
  the trees are large, with long arms and deep branches, and the piles are RATIO times the rest.
The final test of a labelling (test() in build.py) reads the edges only.        usage: two_linear.py trees seed RATIO"""
import os, sys, random
runs, seed, RATIO = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); sys.setrecursionlimit(20000)
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'many_piles', 'build.py')).read().split("if __name__ ==")[0]
def sub(a, b):
    global src; assert src.count(a) == 1, a; src = src.replace(a, b)
sub("C = 300*len(kids)+300", "C = 3000")
sub("    # the start\n    first = []", """    def lf(R, g):
        # the nodes left over at a node of class g, and their classes (section 4 of the page, second table)
        R = [r for r in R if (r[0] if isinstance(r, tuple) else r) not in num]
        if not R: return [], []
        if len(R) == 2: return flat(R), [3*g*i5, 2*g*i5, g*i5, 4*g*i5]
        if isinstance(R[0], tuple): return list(R[0]), [g*i3, 2*g*i3]
        return [R[0]], [g//2 if g % 2 == 0 else None]
    def joint(make):
        # one free number t; everything that depends on it is placed at once
        for _ in range(500):
            ns, rs = make(rnd.randrange(1, P))
            if None not in rs and put(ns, rs): return
        raise Clash
    # the start\n    first = []""")
a = src.index("    for x in s[k:] if cur is not None else []:"); b = src.index("    # everything else\n")
src = src[:a]+"""    S = s[k:] if cur is not None else []; i = 0
    while i < len(S):
        if all(not rest[x] for x in S[i:i+3]) and len(S) >= i+3:
            joint(lambda t: (S[i:i+3], [t, t-cur, 2*t-cur])); i += 3; local['three bare'] = local.get('three bare', 0)+1
        elif not rest[S[i]]: must([S[i]], [2*cur]); i += 1
        else:
            R = rest[S[i]]; c0 = list(R[0]) if isinstance(R[0], tuple) else [R[0]]; j = i+1
            while j < len(S) and not rest[S[j]]: j += 1
            tail = S[i+1:j] if j-i-1 <= 2 else []                       # one or two bare nodes that will get 2t, 4t
            def make(t):
                t = 2*(t//2)+cur % 2; u = (t-cur) % P
                more = lf(R[1:], t); return [S[i]]+c0+more[0]+tail, [t, u]+([u//2 if u % 2 == 0 else None] if len(c0) == 2 else [])+more[1]+[t*2**h for h in range(1, len(tail)+1)]
            joint(make); i += 1+len(tail)
        cur = num[S[i-1]]
"""+src[b:]
sub("""            for _ in range(500):
                if put([x], [2*rnd.randrange(1, P//2)]): break
            else: raise Clash
""", """            def make(t): more = lf(rest[x], 2*(t//2)); return [x]+more[0], [2*(t//2)]+more[1]
            joint(make)
""")
sub("""            for _ in range(500):
                if put(flat(G[1:]), FORM[G[0]](g, rnd.randrange(1, P), rnd.randrange(1, P))): break
            else: raise Clash
""", """            def make(t):
                ns = flat(G[1:]); rs = FORM[G[0]](g, t, rnd.randrange(1, P))
                for z, r in list(zip(ns, rs)):
                    more = lf([a for a in rest[z] if (a[0] if isinstance(a, tuple) else a) not in ns], r); ns = ns+more[0]; rs = rs+more[1]
                return ns, rs
            joint(make)
""")
argv, sys.argv = sys.argv, ['x', '1', seed]
exec(compile(src, 'build.py (changed here)', 'exec')); sys.argv = argv
done = 0; Ns = []; sizes = []; arms = []; tries = []; kinds = {}
while done < runs:
    E.clear(); kids.clear()
    m = rnd.randint(1, 3); part = rnd.choice((1, 2, 3)); zi = m if part == 1 else rnd.choice([i for i in range(m) if (m-i) % 2])
    d = rnd.choice((1, 2, 3, 30, 300)) if part == 1 else rnd.choice((3, 30, 300)) if part == 2 else 1
    w = [new()]
    for i in range(m): w.append(new(w[-1]))
    arm = []; x = w[zi]
    for i in range(d): x = new(x); arm.append(x)
    bare = rnd.random() < .5; base = w+([] if bare else arm)+[arm[-1]]; size = rnd.choice((300, 1000, 3000)); tip = None; deep = rnd.choice((0, .5, .95))
    while len(kids) < size:                                            # deep: how often the last new node gets the next one
        par = tip if tip is not None and rnd.random() < deep else rnd.choice(base) if rnd.random() < .1 else rnd.randrange(len(kids))
        if bare and par in arm[:-1]: continue
        tip = new(par); kids[par].append(tip)
    if not kids[w[0]] and not (part > 1 and zi == 0): kids[w[0]].append(new(w[0]))
    if part == 2 and len(kids[arm[0]]) % 2: kids[arm[0]].append(new(arm[0]))
    if part == 3 and not any((len(kids[w[zi]])-1+len(kids[c])) % 2 == 0 for c in kids[w[zi]]): continue
    a, b = RATIO*len(kids)+rnd.randrange(9), RATIO*len(kids)*rnd.choice((1, 7))+rnd.randrange(9)
    if rnd.random() < .5: a, b = b, a
    for t in range(1, 3001):
        try: num, leaves = label(w, zi, arm, a, b); break
        except Clash: pass
    else: print('NOT LABELLED', part, m, d, len(kids), a, b); sys.exit(1)
    Ns.append(test(w, arm[-1], a, b, num, leaves)); done += 1; sizes.append(len(kids)); arms.append(d); tries.append(t); kinds[part] = kinds.get(part, 0)+1
print(f'two_linear.py: {done} trees labelled with v on 0; cases 1, 2, 3: {kinds[1]}, {kinds.get(2, 0)}, {kinds.get(3, 0)}; rest {min(sizes)} to {max(sizes)} nodes, each pile at least {RATIO} times the rest;',
      f'arms to {max(arms)}; N {min(Ns)} to {max(Ns)}; most values of P tried {max(tries)}')
