# Expected before, actual after

Class A, the root v on slot 0 on every line (fixed-end lemma of `src/whyend`), j = spares of v other than y.

## 1. Tournament of strengthened last moves (`mine.cpp`), every tree to 13 dots, j >= 2
Expected: the last move cannot always be single (fails about 10 to 12, by the Y family). "Single or a pair with a spare" holds to 13.
"Pair with a spare" alone fails small (path-like trees, 7 or 8). "y beside its parent" fails by 9. "y and a spare are the last two dots, in
any manner" holds to 13. "A spare on the far end of the final line" holds to 10 and fails by 12. "Spare on slot 1" fails by 8.
Universal line (one line from which every leaf orbit peels last): fails by 9; two lines cover to 11.
Actual to 11: universal line HOLDS for every rooted tree with two spares (286 of 286 at 11): badly underestimated. Single fails once at 10 and not
at 11. "A spare on the far end", "single or pair with a spare", "y and a spare last two" hold to 11. Beside-the-parent and slot-1 rules die by 6 to 9.
Now expected at 12 to 14: universal fails at 13; the other three hold.
Actual at 14 (1 min 50 s): universal line HOLDS, 4,766 of 4,766 rooted trees; "single or pair with a spare" holds (16,136 of 16,136). Killed: single (one tree at
10, three at 14), a spare on the far end (13), y and a spare last two (12, 13).
## 2. Stronger universal lines (`univ.cpp`)
par: every dot w other than v with a leaf has a leaf that peels last. all: every single leaf does. H (hereditary): for every leaf-carrying w some
leaf of w peels last and leaves a line in H again (so the leaves can be peeled in any order of parents, with partners). C: a chain on which every line is
universal. Expected: par holds with j >= 2 to 13; all fails by 9 (big hubs); H fails by 10; C holds. j = 1 fails at 12; j = 0 at 6.
Actual to 13 (7 s): orb holds for j >= 2 to 13 (j = 1 fails at 12); par FAILS at 12 on one tree (v with 2 spares, c, four legs of length 2);
all FAILS at 11; H FAILS at 10 (j = 3) and keeps failing for every j; C FAILS at 11.
## 3. SU: every leaf peels ALONE from one line (`su.cpp`)
Argument (to be written up): if a line is SU, a further leaf beside a leaf y of the same parent keeps it SU. So SU only has to be shown for trees in
which every dot but v carries at most one leaf. Expected: SU fails for j = 2 at 10, holds for j >= 4 to 13.
Actual SU (10 s): FAILS at 7, and more spares never help: v with two legs of length 2 has no SU line for any number of spares seen (0 to 7).
Pairs are essential. At 14 orb still holds for j >= 2 (4,766); par fails again (c with five legs of length 2).
## 4. Universal lines of chosen trees to 18 dots (`fam.cpp`: every class-A line of one tree)
Expected: c with legs of length 2 whose tips carry different numbers of leaves, so that no two legs are alike, breaks orb by 16 to 18.
Actual: wrong again, orb survives everything tried. All 100 leg trees on 15 and 16 dots; F(2; a, b) with a <= 3 up to 22 dots, although some of these trees
have only 4 lines in all (period 6 in b: 1, 3, 1, 2, 1, 2 universal ones for a = 1).
## 5. How universal lines sit over each other (`climb.cpp`)
U = lines from which every leaf orbit peels last. E1: some U-line of T comes by one move from a U-line. Ey: for every leaf orbit y, some U-line of T
comes from a U-line by adding y. CO: a chain of U-lines from the edge. A1: some leaf y such that EVERY U-line of T - y extends to a U-line of T by y alone.
Expected for j >= 2: E1 holds, CO holds to 13 except one or two trees, Ey fails by 11, A1 fails by 10.
Actual: E1 holds to 12 for j >= 2. CO fails at 11 on F(2; 2, 3) only, Ey fails at 11 on one tree and at 12 (j = 3) on one tree: far better than expected.
A1 fails at 6 and the best share of U(T - y) that extends falls slowly, 0.53, 0.50, 0.45 at 10, 11, 12 dots. So existence survives, "every line" does not.
## 6. The online game (`game.cpp`)
A statement that closes by itself must be a strategy: the next leaf is shown, the player inserts it, nothing is known of the future. Orders tried for
the adversary: any leaf; depth-first; breadth-first. With buffer 1 the player may hold back one shown leaf and use two-leaf moves.
Expected: any order loses by 7 dots, depth-first by 9, breadth-first by 9; the buffer gains 2 dots.
Actual: the player loses at once. Any order: 5 dots (4 with dot 0 on slot 0); depth-first 6 (5); breadth-first 5 (4); the buffer gains nothing.
So no leaf-by-leaf strategy without knowledge of the future exists beyond 5 dots, and a hypothesis must speak about a set of lines of each tree.
## 7. Which rooted trees with 0 or 1 spare have no universal line? Two prescribed last leaves (y1 then y2)?
Expected: the j = 1 failures all have two unequal stars on one dot c with v's side short, like F. Pairs (y1 last, y2 last but one, single or pair)
fail for j = 2 at 9 or 10.
Actual (7): j = 1 has no universal line on 1, 0, 3 or more, 1 trees at 8, 10, 12, 13 dots, and never for F(1; 1, b), b even, b <> 4, b <= 16. For j = 2 every two-star
tree on a stem (78 trees, 18 to 20 dots, as few as 1 universal line of 6) and every three-star tree on 15 to 19 dots (194) has one.
## 8. Universal lines at 30 and 50 dots (`beam.cpp`: beam search along one order, score = leaf-carrying dots whose leaf does not peel)
Here "peels" is static: L minus the leaf (or minus the pair) is graceful; that rest is not checked to be buildable. L itself is built by a chain.
Expected: 30 dots 20 of 20 random trees; 50 dots 10 of 20.
Actual at 15 (univ, 15 min): orb HOLDS for j >= 2, 12,486 of 12,486 rooted trees; j = 1 fails on 2.
Actual (8): the beam along one order started at v often dies: 5 of 20 at 30, 0 of 12 at 50 (no line of T at all). A search failure. Second version:
free order, large branches first, then rebuild from 4 to 16 dots back around the best final line (`climbbig.cpp`). Expected 30: 18 of 20; 50: 6 of 12.
Actual (8, second version): 30 dots 14 of 20 with a par-universal line, often in the first round; the other 6 are left with 1 dot (undecided).
50 dots: every tree is built, none universal in 15 s. chkuniv.py (separate code) re-checked the 14 lines, 0 bad.
## 9. Which pairs? What does a universal line look like? (`look.py` on every universal line of small trees)
Tight family F(2; 1, b): the printed universal lines follow two patterns. b even, n = b + 7: v 0, c n-1, B n-3, A 2, A's leaf (n-1)/2, spares n-2 and n-5, B's leaves the
rest. b odd: v 0, c n-2, B n-3, A 1, A's leaf (n-2)/2, spares n-1 and n-4, rest B. Expected: both graceful and universal for every b >= 4 or so, and buildable.
Actual: universal and buildable for b = 3 and every b from 5 to 30 (27 of 30). Not for b = 1, 4 (other lines do it there); b = 2 does not fit.
Actual (two prescribed last leaves, y1 then y2): only F(2; 1, 2) at 9 and F(3; 1, 2) at 10 fail; all of 11 and 12 hold. Far better than expected.
Expected at 13: 0 failures.
Actual at 13: 0 failures. Longer climbs: 18 of 20 at 30 dots; 50 dots 0 of 8 in 60 s (2 to 12 dots left).
## 10. Prescribed final words (`word.cpp`): the last k dots placed are y_1, ..., y_k in this order (a two-leaf move may take two of them, or y_1 and an
earlier dot). Expected: k = 2 a handful of failures to 11 and none at 12 to 14; k = 3 fails up to 13 on a few trees for j = 2.
Actual: K = 2 has NO failure for j >= 2 to 12; K = 3 one failure at 10, one at 11. Much better than expected. Now nested words (y_i a leaf of what is left): expected K = 2 fails by 9.
Actual: K = 3 plain words: 1, 1, 2 failures at 10, 11, 12. Nested K = 2: failures (2, 1, 1) at 11, 12, 13 only, on (v; c with stem A - x last, B a star): F(j; 1, b).
Nested K = 3, 4 fail from 9 on, still under 1 in 200. All small failures sit on trees where v's only non-spare branch is c with two or three sub-branches.
Expected: the word "A then x" on F(2; 1, b) keeps failing for even b.
CORRECTION: stem.py's all-zero table exposed a bug in word.cpp: with nested words it took a path A - x off as if it were a two-leaf move. Fixed; the
nested numbers above are void. Actual nested: K = 2 fails at 8 (F(2; 1, 1), word A then x), then 1, 5, 5, 7, 16 failures at 9 to 13, for every j. Plain words untouched.
stem.py itself was removed (it asked for something narrower than the word test).
## 11. One line for all next leaves (`fwd.cpp`): for (S, v) with j spares, ONE line on which every dot w <> v (up to symmetry) can take a leaf:
FP by a port; FS by a port or together with a new spare on v; FA by a port or with any second leaf... Expected: FP fails by 7 for every j; FS holds j >= 2 to 9.
Actual (11): FP fails at every j; FS holds for j = 2 only to 7, fails at 8 (j = 2) and 11 (j = 3). "A port or a move with a spare, a line per w" holds for j >= 2 to 11 (it is
the last-move statement of section 1, which holds to 14). Plain words K = 2: 0 failures to 13, ONE at 14 for j = 2, none for j >= 3 to 14.
## 12. Sibling step (`sib.cpp`): from a par-universal line with a leaf y of w that peels alone, put a second leaf beside y. Argument says: graceful
always, single peels survive always, pairs survive when y still peels alone after the pair is gone. Expected: 0 violations; and for j >= 2 at least 95 %
of (T, w), w <> v carrying a leaf, get a universal line of T + leaf this way.
Actual (12): 0 violations on 130,474 steps to 12 dots; 1,083 of 1,135 (T, w) at 12 (95 %).
## 13. Random trees with two spares, 16 and 17 dots, every line (fam). Expected: all have a universal line.
(beam.cpp, the first version of section 8, was removed; climbbig.cpp replaces it.) Second run of climbbig at 30 (25 s, wider beam): 19 of 20. K = 3 plain at 13: 4 failures.
## 14. Two fixed ends (after the helm session's two-end form): trees rooted at an edge v - u, v on slot 0, u on the last slot, all moves strictly inside
IU = a line from which every leaf orbit other than v's spares and u peels last without moving u. j = spares of v, u included if it is one.
Which u work for j >= 2? Expected: u = a spare fails by 9; u = the child with the largest branch holds to 11; every non-spare u fails by 9;
some u always works (it must, almost: only pairs using u itself are lost). A1 with both ends fixed fails by 7.
Actual: "for no u at all" holds (0 failures); u a spare fails at 9 and 13 only (1, 3 trees: exactly the j = 1 failures of section 7 with a spare added, a
cross-check); u the largest branch fails at 8, every non-spare u at 8. A1 with both ends fixed fails at 7 and gets worse.
