# The bare-dot step: the universal line fails at 17 dots, and what a new leaf spoils

**What was found.**

1. **The universal-line hypothesis is false as stated.** "If v has two spares, one buildable line lets every other leaf be the last one added", an Observation to 15 dots in
   [`src/laststep`](../laststep/WRITEUP.md), **Fails** at 17 dots: `(()()((((((())(()(()()()()))))))))`. The same tree with three spares fails at 18. Separate code confirms both: 3,497 graceful lines, 50 of them
   buildable, none universal; and 13,286, 105, none. 16 dots was not searched in full. Four to seven spares repair this tree.
2. **What survives on it.** Every kind of leaf is still last on *some* line, so LAST(2) stands. And if a peel only asks that the rest is *graceful*, not buildable, the tree has 114 universal lines. That weaker notion is enough for
   gracefulness, so it is the better hypothesis to carry (§9).
3. **The one-step induction fails even earlier.** "Some universal line comes by one move from a smaller universal line" (E1) **Fails** at 13, on exactly two trees: F(2; 1, 6) = `(()()((())(()()()()()())))` and
   `(()()((((((())(()())))))))`, which need 2 and 4 moves back. All 4,766 rooted trees on 14 dots have a step again.
4. **The one-spare exceptions have one shape** (§8). All 14 trees with one spare and no universal line to 15 dots become, without their leaves, a spider with three legs, v at the end of one, the others of length 1 and at most 2. For the two
   longest strands, with v next to the branching dot, explicit two-spare lines are written out for every size.
5. **An exact rule for what a new leaf spoils** (§2, argued), and from it **a bare-dot lemma with a stated condition**, the partner of the sibling lemma (§3, argued): if every bracket passes over one gap (a **throat**) and w sits beside
   it, a first leaf on w goes in there and no peel is lost. At 13 dots 31 % of all (S, v, w) with two spares have a universal line with a throat beside w.
6. **No sharper property closes the induction line by line** (§5), and **no rule for y read from T alone** survives 13 dots (§4).

**Argued** (written here; survival rule and throat lemma have one referee so far, [`throat_B`](../../tools/meet/referee/throat_B.md): no gap in the core, two half-lines repaired and now included): survival rule, nested rule (§2), throat lemma and its corollary (§3), the explicit lines of §8 (their peels; that they can be built is checked for b ≤ 40 only).
**Only checked**: everything else. Expected results, written first, are in [`expected.md`](expected.md).

---

## 1. The edge-rooted view does not force the choice

Setting, class A, spares and *universal* as in [`src/laststep/WRITEUP.md`](../laststep/WRITEUP.md) §1. v is on slot 0, u on the last slot; by README §27 both stay there on every line. A
*same-ends step* leaves out a leaf (or a true pair) other than u. All (T, v, u) with at least two spares; u counts as a spare when it is a leaf.

| dots | triples | with a universal line | with a same-ends step from a universal line | exactly one pair (y, smaller line) |
|---|---|---|---|---|
| 10 | 239 | 227 | 226 | 6 |
| 12 | 1,626 | 1,596 | 1,588 | 21 |
| 14 | 11,262 | 11,178 | 11,153 | 66 |

* *Every triple with a universal line has a same-ends step*: **Fails** at 10, `([(())(()()())]()())` ([ ] marks u).
* *Every triple has a universal line*: **Fails** at 8, `([()(())]()()())`.
* At 14 dots 89 % of the triples with a universal line have ten or more working pairs, so nothing singles one out. The few with one pair are mostly trees with very few lines.
* A spare on the far end is a bracket over everything and changes no peel. So "a universal line with a spare on the far end, j spares" is the same as "a universal line, j − 1 spares".

## 2. What a new leaf spoils

T1 is README §24: a leaf peels alone iff every longer bracket passes over it and no shorter one does. A port is a gap under exactly the k longest brackets with w at the right distance (README §26).

**Survival rule.** *Let y go in at a port of w, and let l ≠ w be a leaf that peeled alone before. It still does iff exactly one of these holds: the gap lies under l's bracket; l lies under y's bracket.*

1. An insert keeps the old brackets in order (README §25), and which of them pass over l does not change. So only y's bracket matters for l.
2. By T1, l still peels iff y's bracket passes over l exactly when it is longer than l's.
3. The brackets over the gap are the longest ones, and y's comes next. So y's is longer than l's iff l's is *not* over the gap. ∎

A leaf that did not peel alone never starts to: T1 for l afterwards contains T1 for l before (clause added by the referee).

**Picture.** Short-bracket leaves must be caught under the new bracket; long-bracket leaves must stay out of it.

**Nested rule.** *If a and b both peel alone and a's bracket is the longer, then a's bracket passes over b and b's does not pass over a* (T1 read twice). So each leaf that peels alone lies under the brackets of all those
with a longer bracket; the brackets themselves may cross. This is why singles cannot do everything: in F(2; 1, 1) no step for either tip is single, and pairs take over.

**When is a pair needed?** For lengthening a leg, 10 % of the cases to 14 dots have no single universal step (875 of 8,887) and 3.4 % need a partner that is not a spare (306). It is rare when w hangs on v (1.5 %), commoner below
v (11 %), and commonest when stars with two or more leaves hang beside w (21 % for one star, 6 of 19 for two; `pairmine.py`). **No exact condition on the tree was found.** On the line it is the two rules above.

## 3. The throat lemma

A **throat** is a gap that every bracket passes over. It then lies in the bracket of length 1, so a line has at most one, with one dot on each side. (Such lines are Rosa's α-labelings, 1967; hanging paths and
caterpillars there is in the spirit of the classical constructions. What is used here is only that no peel is lost. No literature search was made for that.)

**Throat lemma.** *Let L be a buildable line with a throat and w ≠ v a dot beside it. Put a leaf y of w into the throat. Then the new line is graceful, y peels alone, every other leaf except w that peeled alone still
does, every pair that peeled together still does, and there is again a throat, between w and y.*

1. All brackets pass over the gap and w is at distance 1, so the gap is a port for w, and y gets length 1. y peels alone, by taking the move back.
2. For a leaf l ≠ w that peeled alone: the gap is under l's bracket, and l is not under y's, which covers nothing. By the survival rule it still peels.
3. w is never in a true pair: if w is a leaf, the bracket of length 1 ends at w, so it is w's own. All others pass over w, so w peels alone.
4. Take a true pair p, q. After taking it out every remaining bracket still passes over the gap and w is still beside it, so y can go in there. The result is L⁺ − p − q, which is therefore graceful and buildable. Neither
   p nor q peels alone from L⁺, since neither did from L and a leaf never starts to. So p, q is a true pair again.
5. The old brackets and y's all pass over the gap between w and y. ∎

**Corollary.** *Call L universal relative to w if every leaf other than the spares can be moved, by a symmetry of (S, v) that fixes w, to one that peels last. If L is so and has a throat beside w, then S with any caterpillar hung on w
(spine starting at w) has a universal line.* The throat always lies between the current spine dot and the last dot put in: put in all leaves of the spine dot first, then its successor, and do not go back. The only thing a throat step can cost is a symmetry
that w had. ∎

So "universal stays universal" is **false** without "relative to w" (smallest 7 dots; 9 with two spares), and *par-universal* does not cure it (8 dots; 9 with two spares): it can be lost exactly when w itself was the leaf that served its
parent. Exact form and proof: referee report, §4.

Check (`throat 13`): 26,032 throat steps from universal lines, 0 violations; 24,902 stay universal and the other 1,130 all lose a symmetry only, if the rests are asked to be
graceful; asked to be buildable, the referee counts 24,898 and 1,134. `check.py`, which shares no code, tested all graceful lines to 8 dots, buildable or not: 0 bad.

**How much it covers.** Share of (S, v, w), S with two spares, w any dot but v:

| dots | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|
| a line with a throat beside w | .42 | .41 | .42 | .42 | .42 | .43 |
| a universal one | .42 | .40 | .37 | .34 | .32 | .31 |

At 12 dots a step with y beside w reaches 36 % of the leg cases and 31 % of the inner cases. Trees without an α-labeling can never be reached by it alone.

## 4. Choosing y

Universal steps for each leaf y (not a spare), trees with two or more spares, 5 to 15 dots (`step 15`). y may come alone, with a spare, or with any other leaf.

| y goes on | cases | a single is enough somewhere | single or with a spare | no universal step |
|---|---|---|---|---|
| A: a leaf (lengthens a leg) | 25,023 | 22,623 | 24,165 | 28, first at 11: `(()()((([]))(()()())))` |
| B: a dot with children, no leaf | 15,944 | 15,783 | 15,884 | 1, at 15: `(()()(((([](((()))))))((()))))` |
| C: beside a leaf | 21,976 | 21,764 | 21,893 | 4, first at 13: `(()()(((((([]())(())))))))` |

[ ] marks y. The failures sit on 27 of 20,286 rooted trees. On four of these, two at 13 and two at 14, *every* leaf fails, so no rule for y can work there. The table counts the trees on which some leaf picked by the rule fails.

| rule | trees where it fails, to 15 dots | first |
|---|---|---|
| case B if any, then C, then A | 5 | 13 |
| case B, else parent with most leaves; case B, else heaviest walk | 5 | 13 |
| parent with most children | 6 | 13 |
| walk from v down the heaviest child | 8 | 13 |
| most leaves on the parent, then nearest / then deepest | 9 / 10 | 13 |
| parent with most leaves; nearest to v | 15; 16 | 13 |
| deepest leaf; tallest walk | 19; 19 | 11 |
| lightest walk; fewest leaves or children on the parent; heaviest or lightest branch at v | 21 to 27 | 11 |

If only single inserts are allowed, every rule dies at 8, on `(()()((())(())))`.

## 5. No property P+ closes the induction line by line

Take any P+ that implies *universal*, and a rule for y. If every P+ line of T − y extends by y to a P+ line of T, then P+ lies inside the largest family with that property, which can be computed backwards from 12 dots
(`closure 12`). Rooted trees with two spares that still have a line in it:

| rule for y | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 |
|---|---|---|---|---|---|---|---|---|
| all | 719 | 286 | 115 | 48 | 20 | 9 | 4 | 2 |
| heaviest walk | 719 | 178 | 33 | 1 | 0 | 0 | 0 | 0 |
| tallest walk | 719 | 175 | 32 | 1 | 0 | 0 | 0 | 0 |
| lightest walk | 719 | 154 | 23 | 9 | 4 | 2 | 1 | 0 |

If y may bring one new spare with it, the family shrinks more slowly (107, 45, 16, 8, 3, 1 of 115 to 2 for the heaviest walk) and is empty at 4 dots. So the candidates of the brief (a port for every leaf-bearing dot, spares on
stated slots, robust under one removal, doubly universal) all fail in this form together, for these three rules.
Not tested: letting y come in together with a leaf other than a spare; that changes the tree in a second place, so the step is no longer "T − y to T". An induction has to choose the smaller line knowing what comes next.

## 6. Larger trees

`bigB` looks for one line L of T in case B with L and L − y both par-universal. The peels are static: the rest is graceful, not checked to be buildable. At 30 dots, 25 s a tree: random 4 of 12, lobsters 7 of 12, spiders 9 of 12, each
re-checked by `chkB.py`. At 50 dots: 0 of 4 in 50 s, though all four trees were built. The rest are undecided, not failures. Nothing in §1–5 is supported beyond 15 dots by search except these 20 trees.

## 7. Trees with enough spares, and what remains

* **Enough spares: Classical.** For every rooted tree there is a number N so that with N or more leaves added at v it is graceful (Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), §5.2, as read in this repo's
  [literature report](../attack2/explore/lit8/REPORT.md); the same idea is in README §16). With enough leaves at v no induction is needed. A search result also mentioned a bound polynomial in n on a problem site; that page
  could not be opened from here, so it is **unverified**.
* **What remains with two spares.** The sibling lemma and the throat lemma cover part of the steps. Not covered: w with no throat beside it, which is most cases. For those the survival rule says exactly what the smaller line must look like, but
  nothing shows that such a line exists, and by §5 it cannot be "any line with a good property".
* **What remains with one spare or none.** Universal lines do not always exist there (§8) ([`src/laststep`](../laststep/WRITEUP.md), from 8 dots on), so nothing here applies.

**Worth trying next.** (a) An induction on *pairs* (T, next leaf): prescribe w, not the line; LAST(2) has that form and is alive to 15 dots and on the trees of §9. (b) Steps that skip: universal lines of T from universal lines several moves down; the largest gap seen is 4.
(c) Which (S, v, w) have a throat beside w: the share does not fall with size, so there may be a rule.

## 8. The one-spare exceptions

A tree with two spares needs its own argument only if the same tree with one spare has no universal line ([`src/laststep`](../laststep/WRITEUP.md) §5). There are 1, 0, 0, 0, 3, 1, 7, 2 of them at 8 to 15 dots (`exc 15 1`). **Observation** (n ≤ 15): v has one
branch; a stem of L edges leads to c; c carries exactly two parts, either two stars (*star* D(L; a, b)), or a star and a dot with one leaf and a star (*hook* H(L; a, b)). In two of the 14 one more leaf sits on the dot before c.

| strand | without a universal line at one spare, all to 18 dots (`excfam.py`) |
|---|---|
| star, L = 1 | (1, 2), and (1, b) for b = 6, 8, 10, 12; not (1, 4) |
| star, L = 2 | (2, 8) |
| star, L = 5 | every (a, b) with a + b odd that was run: (1, 2) to (1, 8), (2, 3), (2, 5), (2, 7), (3, 4), (3, 6) |
| star, L = 6; L = 7 | (2, 3), (3, 4); (1, 2) |
| hook, L = 1 | a odd, b ≥ 4 even: (1, 4) to (1, 10), (3, 4), (3, 6), (3, 8), (5, 4), (5, 6), but not (7, 4); and (6, 1) |
| hook, L = 5 | (1, 4), (1, 6), (3, 4), (6, 1) |

So the exceptions are a describable family, and some strands keep going as far as they were run. The conditions on a, b in the table are Observations. *A parity remark:* on a graceful line the slots of the dots of even degree add up to an even number, because the lengths add up to
n(n − 1)/2. In the strands with L = 1 and one spare, a odd and b even, the only such dots are v (slot 0) and A, so A is pinned to even slots. This is not shown to be the cause.

**Explicit two-spare lines, L = 1, all a.** Start with one leaf x on A.

* **Hook, b ≥ 4 even, h = (b + 8)/2, n = 2h + 1:** v 0, c 2h, A 2, x h−1, d 4, its leaf e 2h−2, B 2h−4, spares 2h−3 and 2h−1, B's leaves on every other slot.
* **Star, b = 3 or b ≥ 5:** the lines of [`src/laststep`](../laststep/WRITEUP.md) §3.
* **Then a − 1 more leaves of A** go in one after the other beside x, on the side away from A.

*Argument for the hook, a = 1.*

1. *Graceful.* v gives 2h, 2h−1, 2h−3; c–A 2h−2; c–d 2h−4; d–e 2h−6; d–B 2h−8; A–x h−3. B's leaf on s gives 2h−4−s: 2h−5 and 2h−7 from slots 1 and 3, then 2h−9..1 from slots 5..2h−5, without h−3 (slot h−1 is x).
2. *x peels alone.* The brackets longer than h−3 are those at v, c and d and B–s with s < h−1; all pass over slot h−1. The shorter ones, B–s with s > h−1, do not.
3. *e and the spare on 2h−3 peel together.* What is left has 2h−2, 2h−3, 2h−4, h−3, 2h−6, 2h−8, and from B 2h−5, 2h−7, 2h−9..1 without h−3: each of 1..2h−2 once.
4. *A leaf of B peels, b ≥ 6.* Take out slots 5 and h. What is left: v 2h−2, 2h−3, 2h−5; c–A 2h−4; c–d 2h−6; d–e 2h−8; d–B 2h−10; A–x h−4; B 2h−7, 2h−9, 2h−11..h−3, h−5..1. Each once. (b = 4 is checked by program.) ∎

*For a ≥ 2*, use the sibling lemma of `src/laststep` §4: a pair without x still peels if x peels alone from what is left after the pair. It does, by the count of step 2 on the lines of steps 3 and 4 and on the star line without slots 3 and h + 1 (b even) or 2 and h
(b odd). So every dot that carries a leaf has one that peels last. ∎

Check (`explicit.py 20 40`): 380 hooks and 740 stars, a ≤ 20, b ≤ 40: graceful, every leaf-carrying dot served, and peeled down to one edge. For the strands with L ≥ 5 no formula was written; a pattern for the star with L = 5, a = 1 repeats for b = 4 to 12 (`fit2.py`).

## 9. Two and three spares are not enough

The hook H(5; 1, 4) is the exception that a second spare does *not* repair. "Best" is the number of leaf kinds, of 3, served by the best line.

| spares | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| dots | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| buildable lines | 18 | 50 | 105 | 191 | 305 | 476 | 680 |
| universal | **0** | **0** | **0** | 6 | 14 | 20 | 26 |
| best | 2 | 2 | 2 | 3 | 3 | 3 | 3 |

* H(5; 1, 8) also fails with two spares (21 dots) and three (22). H(5; 1, 6) with two spares is fine, and so is H(L; 1, 4) for the other L from 1 to 8.
* Among 445 stars and hooks with two spares to 20 dots, H(5; 1, 4) is the only failure; among 355 with three spares, the same. LAST fails for none of them.
* So the statement to carry is one of: (a) LAST(2), one line per leaf; (b) universal with at least four spares; (c) universal with "the rest is graceful" in place of "buildable". Each is alive on every tree tested here; (b) and (c) were not run over all
  trees. The survival rule and the throat lemma hold for (c) as well, since their arguments use gracefulness only.

## 10. How to run

```sh
cd src/bareleaf; mkdir -p out        # g++ and Python; pandas for mine.py, networkx for caseb.py
for p in edge step throat closure rowgen e1 exc allgr bigB; do g++ -O2 -march=native -pthread -o $p $p.cpp; done; g++ -O2 -march=native -pthread -I../laststep -o fam ../laststep/fam.cpp
for i in 0 1 2 3; do ./allgr '(()()((((((())(()(()()()()))))))))' $i 4; done | python3 nouniv.py     # headline 1 (4 s)
./exc 14 1; python3 explicit.py 20 40                                      # §8 (30 s, 2 min); ./exc 15 1 takes 5 min and 6 GB
for J in 1 2 3; do for k in star hook; do python3 excfam.py $J $k 18 | ./fam > out/n.res; python3 excsum.py out/n.res; done; done    # §8, §9
./edge 14 L > out/edge14.txt         # §1 (35 s); lines "T ..." list every triple
./step 14 out/step14.txt             # §4 (30 s);  ./step 15 out/step15.txt takes 6 min and 6 GB
python3 rules.py out/step15.txt; python3 rules.py out/step14.txt 1; python3 pairmine.py out/step14.txt     # §4, §2
./e1 14                              # headline 3: gap to the nearest smaller universal line (30 s)
python3 check.py 8 2,6 3,6 2,8       # separate check of §2, §3 and of F(j; 1, b)
./throat 13                          # §3 (15 s)
for r in heavy tall light; do ./closure 12 $r; ./closure 12 $r free; done          # §5 (11 s)
./rowgen 12 > out/rows12.txt; python3 mine.py out/rows12.txt                       # every bare-dot attempt
for k in random lobster spider; do python3 caseb.py $k 30 12 3 > out/B_$k.txt; TAIL=14 SW=30 STALE=25 ./bigB 150 25 40 < out/B_$k.txt > out/B_$k.res; python3 chkB.py out/B_$k.txt out/B_$k.res; done   # §6
python3 caseb.py random 50 4 5 > out/B_50.txt; TAIL=100 SW=60 STALE=1000 ./bigB 150 50 30 < out/B_50.txt
```

Saved to the scratch store under runs `src/bareleaf: …`: 96,556 rows of kind `step` (every single or with-a-spare attempt to put a first leaf on a bare dot of a universal line, to 12 dots, failures included; attempts with another
leaf as partner are not in it), 33 (T, y) with no universal step, 20 chains at 30 dots, the 50 buildable lines of the 17-dot tree, 22 kills ([`kills.txt`](kills.txt)), and the bulk files `bareleaf/rows13.txt.gz` (416,126 attempts) and `bareleaf/step15.txt.gz`.
