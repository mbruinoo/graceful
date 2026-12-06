<!-- Helper hand-back, saved verbatim by the coordinator. -->

a zigzag deal is exactly an ordered graceful labelling with the centre at the lowest label. The growth condition adds nothing for this family. Proof (**Proved**): with f(r)=0, each inner vertex u is above r, so it must be a local max, so v<u. The outer length u−v is then less than u, so lengths decrease outward and Theorem 7 (README L350) gives a growth placement. The converse is immediate.

**What is already in Nowakowski–Whitehead (NW, Discrete Math. 233, 2001):**
- **Lemma 11 (§12 L774–781) is Classical.** It is NW Lemma 1(iii) (with (ii)), with the same proof.
- **The existence of a zigzag deal for k≡0,1 (mod 3) is Classical**, via NW Theorem 6 and its explicit tables.
- **Not in NW:** the k≡2 centre-0 deal (§15 L1007), the recursive cap rule, non-zigzag deals, skips, slides, Conjecture S, and all of §20. The cap rule is a different construction: it builds long cycles, while NW's labellings are triangles plus at most one loop.

**Enumeration checks** (generic, from the definitions; k≤11 exhaustive):
- Zigzag deals and NW labellings coincide, with 0 exceptions: 1, 2, 4, 32, 76, 1168, 5428 for k = 1, 3, 4, 6, 7, 9, 10. There are none at k = 2, 5, 8, 11.
- These match NW Table 1 bipartition by bipartition for m≤7. NW's text gives **1044 at m=9; two independent programs here give 1168.** I could not find the cause.
- For legs of length 3 the two notions separate (S(3,3,2): 14 ordered vs 6 zigzag deals).

**NW's constructions as growth placements:** I re-typed Tables 2–9 and the small cases. All of them are graceful, ordered growth placements with the centre at 0 for every s≤60 (all 2^s orientations up to 1024). Their Lemma 2 labellings (f(r)=2) are growth placements anchored at a leaf, so they are not deals.

**Credit lines to change:**
- §19 L1284: drop Lemma 11 from "not found".
- §19 L1279: exempt NW from "published centre-0 labellings are not deals".
- §20 L1791: NW has now been opened; there is no overlap with §20.
- §12 L757: credit Van Bussel 2000 Thm 2.3 and NW Lemma 4.
- §13 "one more leg": the 2-star case is NW Lemma 2 (which they credit to Cahit 1994).
- §15 L1005: the k≡0,1 existence is Classical.

**Files:** `REPORT_2star.md` was **not written**. The file write was blocked with "subagents should return findings as text", so the full report (verdict, statement-by-statement table, these suggested changes) exists only as text that this message condenses. The scripts are in `/home/user/graceful/src/attack2/lit/2star/`:
- `enum2star.cpp`
- `nw_table1.py`
- `nw_construct.py`
- `longer_legs.py`

Binaries are in the scratchpad. README is unedited.
