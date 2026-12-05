# Fast check of the hub-set conditions for large J (no tree built):
#  layered (J = 0,1 mod 4): slot pairing H->[J+1,2J] differences 1..J; leaf pairing one leaf per hub,
#  hubs+leaves = [1,2J], |differences| = 1..J.
#  hooked (J = 2,3 mod 4): as above but hub J has slot J+1 and no leaf, hub J+1 has slot 2J and two leaves.
# Plus a full tree check (checkall.check) at M = 1(or 2), 3, 7 for J <= Jfull.
import sys
from allj import *
from checkall import check
def cond(J, slot, L, hooked):
    H = sorted(slot)
    if len(H) != J or sorted(slot.values()) != list(range(J+1, 2*J+1)): return "slot targets"
    if sorted(e-h for h, e in slot.items()) != list(range(1, J+1)): return "slot diffs"
    want = {h: 1 for h in H}
    if hooked:
        if slot.get(J) != J+1 or slot.get(J+1) != 2*J: return "hook"
        want[J] = 0; want[J+1] = 2
    if any(len(L.get(h, [])) != want[h] for h in H) or set(L) - set(H): return "leaf counts"
    cells = H + [f for h in L for f in L[h]]
    if sorted(cells) != list(range(1, 2*J+1)): return "cells"
    if sorted(abs(f-h) for h in L for f in L[h]) != list(range(1, J+1)): return "leaf diffs"
    return "ok"
Jmax = int(sys.argv[1]); Jfull = int(sys.argv[2])
bad = []; n = 0
for J in range(4, Jmax+1):
    if J == 6: continue
    f = {0: pairs_0mod4, 1: pairs_1mod4, 2: pairs_2mod4, 3: pairs_3mod4}[J % 4]
    r = cond(J, *f(J), J % 4 in (2, 3)); n += 1
    if r != "ok": bad.append((J, r))
    if J <= Jfull:
        for M in ([1, 2, 3, 7] if J % 4 in (0, 1) else [2, 3, 7]):
            r = check(J, M, placement(J, M))
            if r != "ok": bad.append((J, M, r))
print(f"pair conditions J=4..{Jmax} ({n} values), full tree check J<={Jfull}: ", "all pass" if not bad else bad[:5])
