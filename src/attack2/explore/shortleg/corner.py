#!/usr/bin/env python3
"""Bottom-corner check for m=1, k=3 (Theorem S2 in the report).
Near the low/high boundary the ranks have fixed roles (near-ladder lemma):  V valley, E even tip, O odd tip, H high.
'variant' gives the roles of ranks H-?.. as a string around the boundary; everything below is V, everything above is H.
Two legs A,B (the legs other than the 2-leg S) must produce the lengths 2,3,...,T (one edge each) with S's tip
(reserved, marked 'S') unused.  Edges of length <= T of a leg form a suffix ending at its tip (lengths decrease
outward... i.e. increase going away from the tip), so we deal lengths 2,3,... in increasing order; each length either
starts the tail of A or B at a free tip, or extends one existing tail outward.  Prints the largest T reachable."""
import sys
sys.dont_write_bytecode = True
def run(core, ntails=2, LO=-30, HI=40):
    role = {}
    for i, c in enumerate(core): role[i] = c
    def R(r):
        if r in role: return role[r]
        return 'V' if r < 0 else 'H'
    best = [1, None]
    used = set(r for r in role if role[r] == 'S')
    # tail: (end label, role-kind of next needed: 'up' means next label must be above (a high), 'down' a valley)
    def rec(L, tails, used, hist):
        if L - 1 > best[0]: best[0] = L - 1; best[1] = list(hist)
        if L > 30: return
        # option 1: start a new tail at a free tip
        if len(tails) < ntails:
            for t in range(LO, HI):
                if t in used: continue
                if R(t) == 'E':   # even tip: neighbour is a high above at t+L
                    u = t + L
                    if u not in used and R(u) == 'H':
                        rec(L + 1, tails + [(u, 'down')], used | {t, u}, hist + [(L, t, u)])
                if R(t) == 'O':   # odd tip: neighbour is a valley below at t-L
                    u = t - L
                    if u not in used and R(u) == 'V':
                        rec(L + 1, tails + [(u, 'up')], used | {t, u}, hist + [(L, t, u)])
        # option 2: extend a tail
        for i, (e, need) in enumerate(tails):
            u = e + L if need == 'up' else e - L
            if u in used: continue
            if need == 'up' and R(u) != 'H': continue
            if need == 'down' and R(u) != 'V': continue
            nt = tails[:i] + [(u, 'down' if need == 'up' else 'up')] + tails[i + 1:]
            rec(L + 1, nt, used | {u}, hist + [(L, e, u)])
    rec(2, [], used, [])
    return best
# roles listed from rank H-1 (index 0) upward; index 1 = rank H.  'S' = the 2-leg's tip (an even tip, reserved).
variants = {
  '(3,0) ladder, S tip at H+1': 'VVSEEH', '(3,0) ladder, S tip at H+2': 'VVESEH', '(3,0) ladder, S tip at H+3': 'VVEESH',
  '(2,1) ladder-alpha, S at H': 'VSVEOH', '(2,1) alpha, S at H+2': 'VEVSOH',
  '(2,1) beta, S at H+1': 'VVSEHO', '(2,1) beta, S at H+2': 'VVESHO',
  '(1,2) alpha': 'VSVOOH', '(1,2) beta': 'VVSOHO',
}
for name, core in variants.items():
    # shift so that index 0 is rank H-1: our run() treats r<0 as valley; core[0] is rank H-1
    T, hist = run(core)
    print(f"{name:32s} roles(H-1..)={core}: A,B alone reach lengths 2..{T}")
