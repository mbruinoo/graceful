# The last step: one line from which every leaf peels

**What was found.**

1. **A cleaner hypothesis than LAST(2).** If v has at least two leaf children, one single line of T, with v on its end dot, lets *every* leaf be the
   last one added, up to symmetry of (T, v). Call it a **universal line**. It exists for all 12,486 such rooted trees on 15 dots, and for all smaller
   ones. **Observation** (n ≤ 15). It implies LAST(2), and so "every tree with two leaves on a common dot is graceful", with one line per tree instead
   of one per leaf.
2. **It survives the attacks made on it.** 129 random trees on 16 and 17 dots, 100 star-of-stars trees on 15 and 16, 194 three-star trees on 15 to 19, 78
   two-star trees on long stems on 18 to 20 dots, F(2; a, b) up to 22 dots. None lacks one. Some of these trees have only four lines in all, and one of the four is universal.
   At 30 dots a slightly stronger form was found for 19 of 20 random trees. At 50 it was found for 0 of 8 in 60 s (undecided).
3. **The tight family is explicit.** F(2; 1, b) has a written-out line in which every kind of leaf peels, for b = 3 and all b ≥ 5 (§3, argued, not refereed).
4. **The step is still not proved.** The step needs *every* line of a family to extend, and each such family tried **Fails**. A universal line of T − y need
   not extend to one of T: the best leaf y works for 45 % of them on average at 12 dots. Some universal line of T does sit over a universal line of a
   smaller tree, for every T with two spares to 12 dots (**Observation**). That is existence again, not a step.
5. **No strategy without foresight.** If leaves are shown one at a time, the player is stuck by 5 or 6 dots, whatever the order (§5).
   So an induction must carry a set of lines, or use what is still to come.
6. **One reduction is argued.** A leaf that peels alone from a universal line can be doubled in place, under a stated condition (§4). This gives a
   universal line of T + (leaf beside a leaf) for 95 % of cases at 12 dots. What is left is a leaf on a dot that had none.

**Argued** (written here, not refereed): the sibling lemma (§4), SU impossible for two legs of length 2 (§4), the lines of §3 (their peels; that the
rest is buildable is checked for b ≤ 30 only), and universal ⇒ LAST(2) (§1).
**Only checked**: everything else. Expected results, written first and often wrong, are in [`expected.md`](expected.md). Two expectations were not separate
from the run: the tournament of §2 was specified in one go, and the word test's first nested numbers were void (a bug, recorded there and fixed).

---

## 1. Setting

Lines, ports, class A and spares as in README §24–26 and [`src/whyend/WRITEUP.md`](../whyend/WRITEUP.md). v is on slot 0 on every line; the fixed-end
lemma (README §27, **Proved**) says nothing is lost: the last move is kept unless it places v, and here y ≠ v. A **spare** is a leaf child of v; j counts them. Trees are written as brackets with v outermost: `(()()(()))` is v
with two spares and one leg of length 2.

A leaf y **peels last** from a buildable line L if L − y is buildable, or L − y − z is buildable for one other leaf z and the two go in as a true
two-leaf move. L is **universal** if every leaf y other than the spares, or some image of y under a symmetry of (T, v), peels last. It is
**par-universal** if every dot w ≠ v that carries a leaf has a leaf that peels last.

*Universal implies LAST(2).* For a non-spare y, relabel by the symmetry and take the last move off. For y a spare, build T − y and hang y at the far
end. ∎ A universal line of a tree is found once and serves all y, so the quantifier over y moves inside.

## 2. The tournament

Each candidate is one sentence, killed by its smallest counterexample. All have v on slot 0, class A, and all rooted trees with the given j.

| candidate, j ≥ 2 unless stated | result | smallest counterexample |
|---|---|---|
| **U**: one line, every leaf orbit peels last | **Observation** n ≤ 15 | – (j = 1: **Fails** at 8, `(()((())(()())))`) |
| the last move is y alone, or y with a spare | **Observation** n ≤ 14 | – |
| the last two dots are any two prescribed leaves of T, j ≥ 3 | **Observation** n ≤ 14 | – |
| the same, j = 2 | **Fails** at 14, one tree | `(()()((((((1(2))(())))))))`, leaves 1 and 2 |
| the last three dots are any three prescribed leaves | **Fails** at 10 | `(1()()((3())(2)))`; 1, 1, 2, 4 failures at 10 to 13 |
| the last two dots are a prescribed path A–x | **Fails** at 8, for each j on a larger tree | F(2; 1, 1) = `((1(2)(()))()())` |
| E1: some universal line comes by one move from a universal line | **Observation** n ≤ 12 | – |
| the same for every leaf y as the leaf added | **Fails** at 11, one tree | `(()()((()()())((()))))` |
| a chain on which every line is universal | **Fails** at 11 | F(2; 2, 3) |
| A1: some y such that every universal line of T − y extends to one of T | **Fails** at 6 | `(()()((())))` |
| one line, every leaf-carrying dot has a leaf that peels last | **Fails** at 12, one tree | `(()()((())(())(())(())))` |
| one line, every single leaf peels last | **Fails** at 11 | `(()()((())(()()()())))` |
| the leaves peel in any order of their parents (hereditary) | **Fails** at 10 (j = 3), 11 (j = 2) | `(()()()((())(()())))` |
| y goes in last and alone | **Fails** at 10; 0, 0, 0, 3 failures at 11 to 14 | `(()()(([])((()()))))` |
| the last move is y and a spare as a true pair | **Fails** at 4 | `([]()())` |
| y and a spare are the last two dots, in any manner | **Fails** at 12, one more tree at 13, none at 14 | `(([](())(()()()()))()())` |
| y goes in last with a spare on the far end | **Fails** at 13, one tree | `(()()(([])(()()()()()())))` |
| two spares on the two farthest slots | **Fails** at 8 | `(([]())()()(()))` |
| y goes in beside its parent | **Fails** at 7 | `(([](()))()())` |
| y goes in on slot 1, next to v | **Fails** at 7 | `([]()()((())))` |
| a spare on slot 1 | **Fails** at 6 | `(()()(([])))` |
| one line has a port for every dot | **Fails** at 5, and at 7 to 11 for larger j | `(()()(()))` |
| one line takes any next leaf, at a port or together with a new spare | **Fails** at 8 (j = 2), 11 (j = 3) | `(()()(()(()())))` |

`[]` marks y; digits mark prescribed leaves. In a prescribed word, two neighbouring dots may go in as one two-leaf move.

**Use of the spares** (thread 2). "y alone or with a spare" is the same as: for every S, v with enough spares and every dot w, some line takes a leaf on
w at a port or together with a new spare. True pairs with a spare alone are not enough, and no fixed place for the spare works.

**Counts.** The mean share of universal lines among all lines, over trees with j ≥ 2, falls: 0.59, 0.49, 0.39, 0.31, 0.23, 0.18 at 10 to 15 dots. The number of lines
grows about 5.5-fold per dot. At 12 dots the fewest universal lines are 1, 1, 1 for j = 2, 3, 4, so there is no slack on the worst trees.

**The failures** (thread 4). Without spares or with one, universal lines are missing for 343 and 2 rooted trees at 15. For j = 1 the family is
F(1; 1, b): none for b = 2 and every even b from 6 to 16, checked to 22 dots. A second spare repairs all of them. Most kills in the table are also of
one shape: v's only branch other than spares is c, and c carries two or three small unequal branches.

**Larger trees.** `climbbig` builds a line by a chain and climbs towards par-universality. Here a peel only asks that the rest is graceful, not
that it is buildable. `chkuniv.py` shares no code with the search; it re-checked the 19 lines at 30 dots, 0 bad. At 50 dots one
of 8 trees was not built at all, and on the others the best line leaves 2 to 12 dots unserved. Nothing was tried at 100, since 50 already defeats the search.

## 3. Explicit universal lines for F(2; 1, b)

v is joined to c and two spares; c to A (one leaf x) and to B (b leaves). F(2; 1, b) with b even has only four lines for b = 6, 8, 10, 12, 14.

* **b even, n = 2h + 1, h ≥ 5:** v 0, c 2h, B 2h−2, A 2, x h, spares 2h−1 and 2h−4, B's leaves on every other slot.
* **b odd, n = 2h, h ≥ 5:** v 0, c 2h−2, B 2h−3, A 1, x h−1, spares 2h−1 and 2h−4, B's leaves on every other slot.

*Argument for b even.*

1. *Graceful.* v gives 2h, 2h−1, 2h−4; A–c gives 2h−2; B–c gives 2; A–x gives h−2. B's leaf on s ≤ 2h−5 gives 2h−2−s, which runs over 3..2h−3 without
   2h−4 (slot 2 is A) and without h−2 (slot h is x). The leaf on 2h−3 gives 1.
2. *x peels alone.* The brackets longer than h−2 are v's three, A–c, and B–s with s < h. All pass over slot h. The shorter ones, B–s with s > h and B–c, do not.
3. *A B-leaf peels (h ≥ 6).* Take out the leaves on 3 and h+1. The new line has 2h−1 dots. v gives 2h−2, 2h−3, 2h−6; A–c 2h−4; A–x h−3; B–c 2; B's leaves
   give 2h−5, then 2h−7..h−2, then h−4..3, then 1. That is 1..2h−2 once each. ∎

*For b odd* the same count works: B's leaves give 2..2h−5 without h−2, x peels alone, and the leaves on 2 and h come out together (left: 2h−3, 2h−4, 2h−6, 2h−5,
h−3, 1, and 2h−7..h−2, h−4..2). ∎

So every kind of leaf peels, for b = 3, 5, 7, … and b = 6, 8, …. That the remaining line can be built is checked by peeling to one edge for all b ≤ 30
in that list (27 of 30 values; b = 1, 2, 4 have other universal lines, from `fam`). This is the first infinite family with universal lines, on the tightest trees found.

## 4. Two small facts for all sizes

**Sibling lemma.** *Let y be a leaf on w that peels alone from a graceful line L. Put a second leaf y₂ of w in the gap beside y, on the side away from w.
Then L⁺ is graceful, y and y₂ peel alone, every other leaf that peels alone from L peels alone from L⁺, and a pair {p, q} without y that peels from L
peels from L⁺ if and only if y peels alone from L − p − q.*

1. The first two claims are the port lemma (README §26).
2. Let l be another leaf that peels alone. L − l is graceful, and closing one slot keeps the brackets in order of length (README §25). So the brackets longer than
   y's still pass over y and the shorter ones still do not: y peels alone from L − l.
3. By the port lemma y₂ can go in beside y in L − l. The result is L⁺ − l, so that is graceful.
4. For a pair, L⁺ − p − q is L − p − q with y₂ beside y. It is graceful exactly when that gap is a port, which is when y peels alone there. ∎

Check: 130,474 sibling steps on par-universal lines to 12 dots, 0 violations; 126,335 of them kept the line par-universal. At 12 dots with j = 2, 1,083 of 1,135 choices of
(T, w) have such a step. All moves are single inserts, so buildable lines stay buildable.

**Two legs of length 2 defeat single peels, whatever the number of spares.** *Let T be v with two legs v–u₁–y₁ and v–u₂–y₂ and any number of spares. No graceful line of T with v on
slot 0 lets both y₁ and y₂ peel alone.*

1. Every dot s hanging on v has a bracket of length s. The slots used are 1..n−1 and so are the lengths, so {y₁, y₂} = {e₁, e₂}, where eᵢ = |uᵢ − yᵢ|. Let e₁ < e₂.
2. y₂'s bracket is longer, so it passes over y₁; y₁'s bracket does not pass over y₂.
3. If y₂ > u₂, then u₂ < y₁ < y₂. As e₂ < y₂, step 1 gives e₂ = y₁ and e₁ = y₂ > y₁ = e₂, a contradiction.
4. If y₂ < u₂, then y₂ < y₁ < u₂. If e₁ = y₁ and e₂ = y₂, then e₁ > e₂, a contradiction. So e₁ = y₂ and e₂ = y₁, and u₂ = y₁ + y₂.
5. If u₁ > y₁, then u₁ = y₁ + e₁ = y₁ + y₂ = u₂, a contradiction. So u₁ = y₁ − y₂.
6. The bracket v–u₂ passes over y₁. A spare on a slot s strictly between y₂ and y₁ has length s > e₁ and does not pass over y₁, so y₁ would not peel. So no spare is there. The
   dot u₁ could be; but then the bracket v–u₁ has length u₁ > e₁ and also stops short of y₁. So nothing lies between them, y₁ = y₂ + 1 and u₁ = 1.
7. Then y₁'s bracket runs from 1 to y₂ + 1. If y₂ ≥ 2 it passes over y₂, against step 2; y₂ = 1 is taken by u₁. ∎

This matches the count for 0 to 7 spares (`su`). It is why two-leaf moves cannot be avoided in any universal line, and why more spares do not help there.

## 5. Why a leaf-by-leaf induction does not close

An existence statement about T − y gives some line, and the step needs a particular one. Three ways round this were tested.

* **A strategy.** Leaves are shown one at a time and inserted at once, any graceful insert allowed, v free. The player loses by 5 dots (any order), 6 (depth-first),
  5 (breadth-first), and holding back one leaf to make a two-leaf move does not help (`game`). With v held on slot 0 it is one dot earlier.
* **A family closed under every extension.** A1 and the hereditary forms fail from 6 and 10 on.
* **Prescribing more.** One prescribed last leaf holds (15), two holds with three spares (14), three fails at 10. Each level would need the next.

**The step, restated.** By the sibling lemma the easy half is a new leaf on a dot that already has one. The open half is a new leaf y on a dot w with no other leaf. E1 says a
suitable y exists for every T to 12 dots. A rule choosing y *and* the universal line of T − y from T is what is missing.

### Both ends fixed

By the two-end form (README §27, **Proved**) a buildable line is built inside its outer bracket v–u, with both dots staying on the ends. So the natural object is
a tree rooted at the edge v–u, and every last move can be taken strictly inside. `edge` repeats the tests there, for v with at least two spares (u may be one).

| statement | result |
|---|---|
| for some neighbour u of v there is a universal line with v and u on the ends and u never moved | **Observation** n ≤ 14 |
| u can be a spare | **Fails** at 9, one tree, `(()()((())(()())))`; three at 13, one at 14 |
| u can be the child with the largest branch | **Fails** at 8, `(()()()(()(())))` |
| u can be any child that is not a spare | **Fails** at 8, same tree |
| some y such that every universal line of (T − y; v, u) extends to one of (T; v, u) | **Fails** at 7; at 13 for 4,016 of 4,333 edge-rooted trees |

So the edge root keeps the hypothesis and shrinks the choice of last moves, but it does not close the step: the last row is the closing form, and it is worse
than with one end fixed. *When u is a spare* the line is one of T − u with u hung outside, so "u can be a spare" for j spares is the
universal-line statement for j − 1. That gives a short reduction: **a tree with two spares needs an argument of its own only when the same tree with one spare has no
universal line.** (Argued: a bracket over everything keeps every last move, by the picture of README §27; not refereed.)
There are 1, 0, 0, 0, 3, 1, 7, 2 such exceptions with one spare at 8 to 15 dots (`univ`), and `edge` finds the same numbers one dot later, at 9 to 14.

## 6. What to try next

* Universal lines for F(2; a, b), all a, b, by the pattern of §3; then for three stars. These have the fewest lines, so the pattern is forced.
* A rule for y in E1: mine which leaf works, using the brackets of the universal line.
* The 5 % of (T, w) with no sibling step: they start with `(([()](()))()())`, the F shape again.

## 7. How to run

```sh
cd src/laststep; mkdir -p out         # networkx only for ../whyend/rgen.py's tree generator; the rest needs g++ alone
for p in mine su univ climb word pairlast fwd sib edge fam climbbig; do g++ -O2 -march=native -pthread -o $p $p.cpp; done; g++ -O2 -o game game.cpp
./mine 14 2                           # §2, kinds of last move (2 min)
./edge 14                             # §5, both ends fixed (40 s)
./univ 13; ./univ 15                  # §2, universal lines and stronger forms (7 s; 15 min, 5 GB)
./climb 12                            # §2, E1, chains of universal lines, A1
./word 14 2; ./word 13 3; ./word 13 2 2 1; ./fwd 11; ./su 13     # §2, prescribed words (last argument 1: nested, paths allowed), §4
for r in any dfs bfs; do ./game $r 0 14 0; ./game $r 1 14 1; done # §5
(for n in 15 16; do for k in legs far own; do python3 attack.py $k $n; done; done) | ./fam
(python3 attack.py rand 17 60 3; python3 attack.py deep 16 100 4) | ./fam        # stopped after 110 s: 129 of 160 trees
python3 famgen.py 1 1 1 2 22 | ./fam; python3 famgen.py 2 1 1 3 22 | ./fam; python3 famgen.py 2 4 14 2 20 | ./fam
python3 attack.py three 0 | ./fam
python3 tight.py 30; ./sib 12         # §3, §4
python3 ../whyend/rgen.py random 30 20 5 last 2 > out/r30.txt; CHAIN=out/ch30.txt TAIL=14 SW=30 STALE=25 ./climbbig 150 25 40 < out/r30.txt > out/r30.res
python3 chkuniv.py out/r30.txt out/r30.res; python3 tosave.py > out/rows.jsonl   # rows for tools/scratch
python3 ../whyend/rgen.py random 50 12 6 last 2 | head -8 > out/r50.txt; TAIL=100 SW=60 STALE=1000 ./climbbig 150 60 30 < out/r50.txt
```

`fam` prints n, the number of lines, then the numbers of universal (`orb`), par-universal (`par`) and fully universal (`all`) lines. `climbbig` uses the clock, so its counts vary a little.
`pairlast` is an earlier, stricter form of `word 13 2`: the order of the two leaves is also fixed inside a two-leaf move, which **Fails** at 9 and 10 on F(2; 1, 2) and F(3; 1, 2) and
holds from 11 to 13. Saved to the scratch store: 19 chains, 27 explicit lines, 20 killed candidates. No `dead` rows were saved: the enumerations keep none.
