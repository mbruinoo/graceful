# Referee A: the short start (`LONG_ARMS_SHORT.md`) and the end junctions (`LONG_ARMS_4_ENDS.md`), 29 Dec 2026

**Both pages (part 2 below).** `LONG_ARMS_4_ENDS.md`: **stands**. And yes: the short start removes the `0 0` condition and
brings 160 nodes down to 85, or to nothing when the colours favour order I.

**Short start (part 1). Verdict: stands, with one wording repair in Theorem 3′.** Theorems 1′, 2′ and 3′: no counterexample, no gap that needs
a new idea.

## Expected weak places, written before attacking
1. The joins of the start to the rest (x – b, u – t) and whether the asked places exist.
2. Colour counts at u and x; arms that begin 0 0.
3. "Mixed" is not symmetric (it drops five letters at one end, four at the other), and X′ in Theorem 3′ is read from
   the other end. **This one is real.**
4. Boundary sizes; arms whose start is short; three 0s across the cut between start and rest.

## The repair (Theorem 3′)
The proof says X′'s shortened top stretch "is still good (it contains the good tail)". The tail is good read from X's
**root**. In the join, a top stretch R is read from **u** (`trees.py`, `cond`), the other direction, and in that
direction the shortened stretch need not be mixed.

Example: the top stretch of X read from its root is the 8 letters 0 0 1 0 0 1 0 1 (the table's start is the first 7) followed by a
tail of 1s and 3s with one 2 fifth from the end. The whole stretch R is mixed, the tail is mixed, the shortened stretch
read from u is **not**. With the children and the outer join in `work_long_arms_short_A/rev.py`, `trees.py`'s own
`label` stops on its assertion. The tree (554 nodes) still has an α-labelling by the page's construction: built and
tested from the definition, root on 0 and on K.

**Fix.** In the class M′, ask that R be mixed **read from at least one end** (or: from the fourth letter to the fourth
from the end, not all 1/3 and not 0 and 2 in turn). Lemma 1's window (letters 4 to 4th from the end) is symmetric and
contains both readings of "mixed", so Statement D still applies, and X′ read from its root contains the good tail. No
other step is affected: the other long pieces (X′ of a single stretch, A) are read in the tail's direction.

## Checked by hand
- Order II: levels 1, 2, 3 are g–u (4 = 4), x–b (δ = δ), u–t ((w − 4) + (o(X) − w) = o(X) − 4). The pairs (δ, 5) for X′
  and (o(X) − 4, 1 or 5) for Y are pairs of D and exist.
- Order I: A has at least o(X) − 1 ≥ r(Y) + 3 nodes on the colour of its first node; all three edges hold.
- X′ and A are supersets of the tail, in the same direction, so mixed; X has no 0 0 0, so neither has one.
- Theorem 2′: (depth 4, depth ≥ 5) is a pair of D for every q ≤ K; 29 nodes give 10 per colour (at most 3 edges per
  node, so one colour is at most twice the other plus one).
- Theorem 3′: K of a shortened top stretch is at least 9 − 6 = 3 ≥ δ; the children's conditions do not involve the
  removed letters.

## Checked by program (own builder and own test; `work_long_arms_short_A/`)
Long pieces come from the page's `piece.cpp`, used as an oracle; every whole tree is tested from the definition.

| what | sizes | result |
|---|---|---|
| table: every row from the definition; every 8-letter word without 000 has a start (`run.py rows`) | | 608 rows right, 60,705 words |
| Theorem 1′, tried with every start of the table; G and tail 26–29 nodes, ends 0 0, lone irregular letter; mostly o(X) − r(Y) = 2, 3, 4 (`run.py one 1 2`) | | 1,099 right (order I 578, order II 521) |
| Theorem 2′, every far place 0…K; R 26–29 and 40 (`run.py two 2 800`) | | 807 right |
| Theorem 3′, heights 1–4; Y by place, by depth, t = K_Y (`run.py three 3 300`) | | 300 right |

The edge d = K_Y was not hit. No exhaustive search of the smallest covered trees (about 80 nodes and up): the
constructions at those sizes give the labellings directly. Statement D and the labeller were not re-examined.

## My own lead (not proved here; for the author of the page)
The same remark gives more than the repair: "mixed" can be replaced **everywhere** by the direction-free condition
above (Lemma 1's window), which admits more stretches. 200 trees of Theorem 1′ in which G, Y and the tail have their
only letter other than 1/3 on the fourth place from an end (so none is mixed) were built and are right
(`wide.py`). For the tail this needs only that X′ contains it.

## Small points
- "R" in Theorem 2′ may be read either way once the repair is made; say so.
- `trees.py` leaves out R ending 0 0 in modes 2 and 3. It need not: such stretches passed here.

# Part 2: `src/lobster/LONG_ARMS_4_ENDS.md`

**Verdict: stands.** No counterexample, no gap.

**Expected weak places, written first:** the root argument with exempt junctions (Helly, and one exempt junction needing no
condition 4); the extra cut of R and whether (Q) is then ever asked of an exempt junction; the sizes of U and X′; the two
orders.

**Checked by hand.**
- Root: C(w) and C(u) disjoint would make B(w), X, Y the whole tree, but s(w) is a stretch at w ≠ u, so it is neither arm
  nor in B(w). A node of the common part loses a neighbour only through its own C(y): at most one at a junction of W, two
  at an exempt one. So the part has two ends, each a spine end or an exempt junction.
- Cut of R: upper piece at most B + 25, lower at least (B + 100) − (B + 25) = 75. A cut R is exactly the case in which (P),
  not (Q), is asked of the exempt junction.
- The four edges of order II and the three of order I hold; every long piece asked of D is rich with at least 71 nodes;
  every pair asked has one place within 4 of an end of its side and the other at least 5 from it.

The authors' run was reproduced by the deputy; not repeated.

## The combined theorem (argument, not refereed by anyone else)

> Theorem of `LONG_ARMS_4_ENDS.md` §1, with condition 1 replaced by: **each u in E has arms X, Y such that X has at
> least 85 nodes, or o(X) ≥ r(Y) + 4.** (Arms have at least 75 nodes and are rich, as every stretch of T.) The `0 0`
> condition goes. Conditions 2, 3 and 4 are unchanged.

So at an exempt junction only one thing is still asked: two arms that are both under 85 nodes must be unbalanced in
colour in one of the two ways, o(X) ≥ r(Y) + 4 or o(Y) ≥ r(X) + 4. Weaker still in place of "at least 85 nodes": X with
its first 8 letters taken away has at least 26 nodes and inner letters neither all 1/3 nor 0 and 2 in turn.

**Proof.** Only order II of ENDS §2 changes; order I uses nothing about X beyond richness and 75 nodes (A = X without its
first letter has at least 71). In order II (o(X) ≤ r(Y) + 3, so X has 85 nodes) take for U the node u with the **start**
P of X from `starts.txt` (2 to 8 letters; X has no 0 0 0, so one exists, also when X begins 0 0), and X′ the rest of X.
U carries its row: u on place 4, x at a depth δ ≤ 3. X has at least 22 letters, so X′ has at least 14, hence 8 inner
letters in a row of X: rich enough that D excludes no pair; it has at least 85 − 32 = 53 nodes. Ask D for b on place δ and
the far end on place 5. Blocks R, U, X′, Y as before, with the edge x – b now "δ = δ" and u – t unchanged:
(w − 4) + (o(X) − w) = o(X) − 4, w the nodes of P on u's colour. Y's first node goes on place o(X) − 4 ≤ r(Y) − 1. ∎

**Check.** `work_long_arms_short_A/ends_short.py` is the authors' `ends.py` with order II replaced as above, arms of 85
nodes and up, and half of the X made to begin 0 0 (so the builder is theirs; the test of each whole tree from the
definition and against the intended tree is kept). Seeds 11, 12, 13 (300 trees each) and 21 (60, a row of 6 to 30
junctions): **960 right**, 236 to 8,912 nodes, 860 exempt junctions joined by order II; about half the long arms begin
0 0; every start length 2 to 8 occurs.

**Not decided:** whether 85 can be 75. An X of 19 to 21 letters may, after its start, have only 1s and 3s as inner
letters, and then D does not promise the pair.
