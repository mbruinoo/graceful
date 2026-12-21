# Expected before, actual after

Class A, v on slot 0, at least two spares (leaves on v). U = universal line (every leaf orbit of (T, v) other than the spares peels last). Restriction = delete the dots of a piece and close up.

## 0. Is the par-universal form alive at all? (`fam` on the four-legs tree, `core`)
The brief asks for par-universal lines (every leaf-bearing dot, no symmetry). The table in src/laststep says that form **Fails** at 12 on `(()()((())(())(())(())))`, README 28 lists it as an Observation to 15.
Expected: the table is right; the form with symmetry is the one alive to 15.

## 1. Depth d at 15 (`e1 15`)
Known: d = 1 for every tree to 14 but two at 13 (2 and 4). Expected: d = 1 for all 12,486 trees at 15, perhaps one or two exceptions with d = 2.

## 2. Pieces (`restrict`)
For each T and each piece: is there a universal line of T whose restriction to T minus the piece is universal?
Expected: (a) all leaves of one dot: some w works for nearly every T, every w does not. (b) a whole branch below a dot: legs work often, large branches rarely. (c) one leaf from every
leaf-bearing dot: about half of the trees, falling. (d) all leaves at once: under a third, falling. The two bad trees: F(2;1,6) saved by taking the whole 6-star; the other by a branch.
Actual (12 dots 1 s, 14 dots 28 s; `an.py`): (a) some dot works for 98 to 99 %. (c) and (d) far better than expected, and they leave no choice of piece: 705 and 703 of 718 at 12, 4,718 and 4,698 of 4,765 at 14 (99.0 %, 98.6 %),
the failing share falling from 9 on. (b) looked perfect, but that is empty: cutting the only branch at v leaves a bare star, always universal. Proper branches are counted apart from now on.
Section 0, actual: `(()()((())(())(())(())))` has 39 lines, all universal up to symmetry, none par-universal. So README 28's "par-universal ... all n to 15" is wrong in that wording.

## 3. Reduction by twins (`core`)
M-good line: every dot with the maximal number M of leaves has one that peels alone, and every other dot has a leaf that peels alone or in a pair that leaves those single peels intact.
Expected: M = 1 fails at once (two short legs, 7 dots). M = 2: a few failures. M = 3: none to 14 (few trees that small).
Actual (14 dots, 19 s): fails for every M. With t = M: v with two equal stars of M leaves each never has a line in which both stars have a leaf peeling alone, M = 1, 2, 3, 4. Share good at 14: 26 % (t = 1), 91 % (2), 98 % (3), 99 % (4).

## 4. Two stars on v (`twostar`): v joined to u1 (a leaves), u2 (b leaves) and any number of spares; all graceful lines, v on slot 0
Question: can both stars have a leaf that peels alone? Expected: never, for no a, b (the proof for a = b = 1 in README 28 should stretch).

## 5. Every line of S, all leaves at once (`omni`)
S = T without its leaves (spares kept). Is there one universal line of S that extends to a universal line of every T over S (to 13 dots)? Expected: no, dead by S of 6 dots, but coverage over 80 %.
Actual (4): never, all graceful lines to 15 dots; argued for all sizes afterwards (WRITEUP, two-stars lemma). `twoalone`: it needs that nothing else is there; in general trees two dots next to v do both peel alone now and then.
So F must be one dot at a time.

## 6. One fat dot (`onefat`)
f-good: one chosen dot f has a leaf that peels alone; every other leaf-bearing dot (up to symmetries fixing f) has a leaf that peels alone, or in a pair that leaves f's peel intact.
Expected: with one leaf on f it fails for 5 to 10 % of (T, f); with two leaves 2 %; with three, none to 14.
Actual (6): not what I expected: the failing pairs move up with the leaves on f, `(([()^b](()))()())` is never f-good for b = 2..6. Reason (`fatf.py`): in F(j; a, b) no line lets a leaf of each star peel alone, all a <= 2 in range, up to 18 dots.
So no bound on the number of leaves helps: the twin reduction dies in every form tried.
Actual (5): dead at 6 as expected in the strict form, but the coverage is far higher than the leaf-by-leaf one: one single line of S covers on average 95, 95, 91, 93 % of all T over it at |S| = 6, 7, 8, 9 (all leaves), 100, 99, 97, 93 % (one per dot).

## 7. Which lines of S are omni?
Expected: lines with a throat, and lines where the leaves of S sit in the middle (many ports).
Actual (7): yes for the throat: at 7, 8, 9 dots a throat line covers .91, .84, .79 against .59, .52, .53 without. Lines with a port for every dot that must get a leaf: .86, .83, .82 against .59, .53, .54. For S = v + one leg the zigzag line covers everything (caterpillars, known).
Section 2 at 15 dots: (c) 12,401 and (d) 12,324 of 12,485 (99.3 %, 98.7 %). Nothing among e, a, b, c, d works for one or two trees at each size from 11 on, F(2; 1, b) with b even among them.

## 8. Chains of whole layers (`hered`)
Hc: L is universal and its restriction to T' (one leaf off every leaf-bearing dot) is Hc again, down to the star. Hd: the same with all leaves off.
Expected: Hc on 90 % of trees at 14, Hd on 93 %; both falling slowly with n.
Actual (8, 13 dots): Hc 687 of 719 at 12, 1,735 of 1,842 at 13; Hd 686, 1,744; either 701, 1,792 (97.3 %). Better than expected, but the failing share GROWS (1.7, 2.1, 2.5, 2.7 % for either at 10 to 13).

## 9. Mixed chains (`mixed`): H* = universal, and one step of any kind (single leaf, true pair, all leaves of one dot, one per dot, all leaves) leads to an H* line
Expected: fails for a handful at each size, all of the F shape (two unequal stars on one dot) or that shape on a stem.
Actual (9): H* missing for 1, 1, 3, 5, 11 trees at 9 to 13. All of them have exactly two spares; more shapes than F at 13. With three or more spares none is missing.

## 10. Three spares (`mixed 14`, He = the same with leaf-by-leaf steps only: every line of the chain universal)
Expected: with j >= 3, H* exists for all trees at 14. He with j >= 3: a few exceptions by 13.
Actual (10, 14 dots, 40 s): He with j = 3 fails first at 12, one tree, `(()()()((()())(()()())))`; H* with j = 3 survives 13 and fails at 14 on two trees, `(()()()((((((())(()()))))))` and `(()()()((())(()()()()()())))`:
the two trees of row 74 with one more spare. With four or more spares H* is still complete at 14 (719 trees), He is not (one tree at 13, one at 14).

## 11. Layers at 30 and 50 dots (`bigL`): L par-universal and L minus the layer graceful and par-universal (static peels)
Expected at 30 dots, 20 s per tree, 8 trees a kind: layer c: random 2, lobster 4, spider 6. layer d: random 3, lobster 5, spider 6. At 50: none found.
Actual (1): `e1 15`: d = 1 for all 12,486 trees at 15. Only the two trees at 13 have more.
Actual (4, more stars): with a third star the lemma is lost, but late: first at 11 dots, five stars of one leaf each, one line.
Actual (11): 30 dots, layer c: random 4, lobsters 2, spiders 3 of 8; layer d: 3, 3, 3 of 8. 50 dots: 0 of 4 found for each, all trees built. All hits re-checked by `chkL.py`.
