# The bare-dot step: what lets a first leaf go onto a dot, and why "universal from universal" is not an induction

**What was found.**

1. **The one-step induction is dead.** "Every (T, v) with two spares has a universal line that comes by one move from a smaller universal line" (E1 of
   [`src/laststep`](../laststep/WRITEUP.md), seen there to 12 dots) **Fails** at 13, on exactly two trees: F(2; 1, 6) = `(()()((())(()()()()()())))` and
   `(()()((((((())(()())))))))`. They need 2 and 4 moves back to the nearest smaller universal line. All 4,766 rooted trees on 14 dots have a step again. The universal line itself survives.
2. **No sharper property repairs it by "every line extends".** Fix y by walking from v down the heaviest, tallest or lightest child. Then no property P+ that implies *universal*,
   whatever its wording, has "every P+ line of T − y takes y, alone, and gives a P+ line of T": looking ahead to 12 dots, the largest such family is empty on every tree of 5 dots (§5). **Fails.**
3. **An exact rule for what a new leaf spoils** (§2, argued). After y goes in at a port, a leaf l that peeled alone still does **iff exactly one** of these holds: the gap lies under
   l's bracket; l lies under y's bracket. 26,659,823 cases to 15 dots, 0 exceptions.
4. **A bare-dot lemma with a stated condition, the partner of the sibling lemma** (§3, argued). If every bracket of a universal line passes over one gap (a **throat**) and w sits beside it,
   a first leaf on w goes in there and nothing is lost. It repeats, so a path or a whole caterpillar can be hung on w. 43 % of all (S, v, w) with two spares have a line with a throat beside w at 13 dots, and
   31 % a universal one.
5. **Which y?** Every rule read from T alone dies at 11 or 13 dots (§4). A first leaf on an *inner* dot is the easy case: one failure in 15,944 cases, at 15 dots. The hard
   case is lengthening a leg, and even there 28 of 25,023 cases fail.

**Argued** (written here, not refereed): survival rule, nested rule (§2), throat lemma and its corollary (§3).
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

**Picture.** Short-bracket leaves must be caught under the new bracket; long-bracket leaves must stay out of it.

**Nested rule.** *If a and b both peel alone and a's bracket is the longer, then a's bracket passes over b and b's does not pass over a* (T1 read twice). So the leaves that peel alone, taken by falling
bracket length, lie one inside the other. This is why singles cannot do everything: in F(2; 1, 1) no step for either tip is single, and pairs take over.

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
   p nor q peels alone from L⁺, by the survival rule. So p, q is a true pair again.
5. The old brackets and y's all pass over the gap between w and y. ∎

**Corollary.** *Call L universal relative to w if every leaf other than the spares can be moved, by a symmetry of (S, v) that fixes w, to one that peels last. If L is so and has a throat beside w, then S with any caterpillar hung on w
(spine starting at w) has a universal line.* The throat always lies between the last two dots of the spine: put in the leaves of the spine dot first, then its successor. The only thing a throat step can cost is a symmetry
that w had. ∎

Check (`throat 13`): 26,032 throat steps from universal lines, 0 violations; 24,902 stay universal and the other 1,130 all lose a symmetry only. `check.py`, which shares no code, tested all graceful lines to 8 dots, buildable or not: 0 bad.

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
| C: beside a leaf | 21,976 | 21,764 | 21,893 | 4, first at 13: `(()()(((((([]())(()))))))))` |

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
* **What remains with one spare or none.** Universal lines do not always exist there ([`src/laststep`](../laststep/WRITEUP.md), from 8 dots on), so nothing here applies.

**Worth trying next.** (a) An induction on *pairs* (T, next leaf): prescribe w, not the line; LAST(2) has that form and is alive to 15 dots. (b) Steps that skip: universal lines of T from universal lines several moves down; the largest gap seen is 4.
(c) Which (S, v, w) have a throat beside w: the share does not fall with size, so there may be a rule.

## 8. How to run

```sh
cd src/bareleaf; mkdir -p out        # g++ and Python; pandas for mine.py, networkx for caseb.py
for p in edge step throat closure rowgen e1 bigB; do g++ -O2 -march=native -pthread -o $p $p.cpp; done
./edge 14 L > out/edge14.txt         # §1 (35 s); lines "T ..." list every triple
./step 14 out/step14.txt             # §4 (30 s);  ./step 15 out/step15.txt takes 6 min and 6 GB
python3 rules.py out/step15.txt; python3 rules.py out/step14.txt 1; python3 pairmine.py out/step14.txt     # §4, §2
./e1 14                              # headline 1: gap to the nearest smaller universal line (30 s)
python3 check.py 8 2,6 3,6 2,8       # separate check of §2, §3 and of F(j; 1, b)
./throat 13                          # §3 (15 s)
for r in heavy tall light; do ./closure 12 $r; ./closure 12 $r free; done          # §5 (11 s)
./rowgen 12 > out/rows12.txt; python3 mine.py out/rows12.txt                       # every bare-dot attempt
for k in random lobster spider; do python3 caseb.py $k 30 12 3 > out/B_$k.txt; TAIL=14 SW=30 STALE=25 ./bigB 150 25 40 < out/B_$k.txt > out/B_$k.res; python3 chkB.py out/B_$k.txt out/B_$k.res; done   # §6
python3 caseb.py random 50 4 5 > out/B_50.txt; TAIL=100 SW=60 STALE=1000 ./bigB 150 50 30 < out/B_50.txt
```

Saved to the scratch store under runs `src/bareleaf: …`: 96,556 rows of kind `step` (every single or with-a-spare attempt to put a first leaf on a bare dot of a universal line, to 12 dots, failures included; attempts with another
leaf as partner are not in it), 33 (T, y) with no universal step, 20 chains at 30 dots, 20 kills ([`kills.txt`](kills.txt)), and the bulk files `bareleaf/rows13.txt.gz` (416,126 attempts) and `bareleaf/step15.txt.gz`.
