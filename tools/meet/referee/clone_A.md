# Referee A: the clone lemma, the family F, and why one spare fails for even b

Items refereed: sections 1, 2 and 4 of [`src/f2/WRITEUP.md`](../../../src/f2/WRITEUP.md). I read no other report on that file. All checks below use my own code in [`work_clone_A/`](work_clone_A/); of the worker's files only the base lines ([`bases.txt`](../../../src/f2/bases.txt)) were used, as data. I read `bases.py` and `classify.py`, but ran neither.

| # | Claim | Verdict |
|---|---|---|
| 1a | L − D is graceful, brackets in the same order | **NO GAP FOUND** |
| 1b | All copies put in at once: graceful | **NO GAP FOUND** (one remark on "beside") |
| 1c | Every clean set of L, and the set of copies, is clean on L′ | **NO GAP FOUND** |
| 1d | Buildable form, \|D\| ≤ 2, class A | **GAP REPAIRED** (one line: the move is legal in either case) |
| 1d′ | Second sentence of (d), which does not repeat "k ≤ 2" | **FALSE** for \|D\| = 3, at 7 dots. True for \|D\| ≤ 2, which is all that is used |
| 1e | Corollary (cones) | **NO GAP FOUND** |
| 2a | Coverage table: stars L = 1 to 6, hooks L = 1 to 4, two spares, all a, b | **NO GAP FOUND**; the exceptions are exactly those listed |
| 2b | Three stars, one spare, all (a, b, c) ≥ 3; the lists of small cases | **NO GAP FOUND** |
| 2c | H(1; a, 1): no cloning line for a ≤ 8, a universal line for 3 ≤ a ≤ 11 | Confirmed by computer; it is an **Observation**, as the file says |
| 2d | Three spares, stars L = 5 and 6 | **Not settled here**: confirmed in part (below) |
| 4a | Turning the line round; end bound; parity | **NO GAP FOUND** |
| 4b | The formula list is complete for every b ≥ 2 | **GAP REPAIRED** (why nothing new appears for large b). Rests on a finite computer solution, done again independently |
| 4c | One spare fails for every even b ≥ 6 | **NO GAP FOUND**, given 4b. Needs v on slot 0 |

**Bottom line.** The clone lemma is right as a statement about graceful lines, for clean sets of any size and with no condition on v. The family results and "one spare fails for even b" follow as claimed.

## Which hypotheses each statement needs

| Statement | v on slot 0? | graceful or buildable | class of moves |
|---|---|---|---|
| (a), (b), (c) | not needed; v plays no role | graceful only | none |
| L′ keeps v on slot 0 | yes, and v ∉ D | – | – |
| (d), both sentences | v on slot 0 with v ∉ D, if builds are to stay pinned | L (or L − E) buildable | **class A, \|D\| ≤ 2** |
| Cones | v on slot 0 for the spares step | graceful; buildable if base line and rests are | A for the buildable form |
| Table, L ≤ 4, and three stars | yes | buildable line, buildable rest | A |
| Table, L = 5, 6 | yes | graceful line, graceful rest | none |
| End bound, formula list | yes: it puts a neighbour of v on the far end | graceful only | none |
| One spare fails | **yes**, false without it | fails already for graceful | none, so it fails in every class |

* **(d) with three leaves fails.** Smallest: 7 dots, brackets `1-2 2-4 3-6 0-4 0-5 0-6`, D = {1, 3, 5}. L is buildable, L′ (10 dots) is not. For the second sentence: `2-3 4-6 1-4 2-6 0-5 0-6`, D = E = {1, 3, 5}. L − E is buildable, L′ − E is not. The second sentence should repeat "k ≤ 2"; its proof uses it ("one move above").
* **Class N fails** for clean pairs: 7 dots, `0-1 2-4 3-6 0-4 0-5 0-6`, D = {2, 5}.
* **Classes T and B, first sentence of (d), clean pairs: Observation**, 0 failures for L on n ≤ 10 (11,823 and 32,933 pairs). The write-up does not claim this and its argument does not give it. For one leaf it is the sibling lemma ([README §28](../../../README.md#28-twins-a-leaf-that-comes-off-cleanly-can-be-doubled-in-place)).
* **One spare, v not on slot 0.** For b = 6 the line `2-3 3-5 1-4 1-5 0-5 0-6 0-7 0-8 0-9 0-10 0-11`, with v on slot 1, lets x (slot 2) peel.

## 1. The clone lemma

I redid each step.

* **(a)** β loses c(β) = r(β), so it lands on its rank among the brackets left. ✓
* **(b)** *Remark.* "Beside p" must mean directly beside. Two copies could share a gap only if p and q are neighbours whose brackets point away from each other. Then neither bracket passes over the other dot, so the longer one has c = 0 and r ≥ 1, and D is not clean. So the instruction is never ambiguous. The k free lengths \|p\| + r(p) + 1 are distinct, and p′ passes over q′ exactly when it passes over q. ✓
* **(c)** All four cases (old bracket or copy, E or D′) check, also when E and D overlap. Only the order of the lengths is used. ✓
* **(d), repair.** Class A asks for a true pair or a single insert, and the text says "one move" without saying which. Both counts c and r add up over disjoint sets. So *if {p, q} is clean, then p is clean alone iff q is.* If neither is, no halfway line is graceful and the pair is a true pair. If both are, the move is two single inserts. Either way L′ is buildable. The same remark shows that a dot served by a clean pair really has a leaf that is last. ∎
* **Cones.** Marks are clean sets, so (c) keeps them all through every later cloning. A c-star keeps its mark even when the partner's star grows. A far-end spare has the longest bracket and passes over all of D: c = r = \|D\|. ✓

| Check | Result |
|---|---|
| Every graceful line on 3 to 11 dots, every clean set of *any* size, slot 0 allowed (`lemma.cpp`) | 184,202 lines, 879,690 clean sets, 32,976,522 pairs (D, E): **0 violations** |
| All lines on 12 dots, four shards | 1,112,032 lines, 4,400,988 clean sets, 169,959,132 pairs: **0 violations** |
| (d), \|D\| ≤ 2, L on n ≤ 10, class A decided from the top down | 61,025 and 1,024,573 cases: **0 violations** |
| Random lines, mean 40 / 60 / 81 dots, largest 141 (`biglemma.cpp`) | 39,638 lines, clean sets up to 8 leaves and more, 35,625,600 pairs: **0 violations** |

To 10 dots my count gives the write-up's 28,570 lines and 115,535 clean sets (at most 4 leaves, slot 0 left out). Of 50,665 pairs that peel there, 35,095 are clean, so the pairs left out ("02" blocks) are about three in ten.

## 2. The family

**The table.** `base.cpp` checks the shape and marks of all 28 base lines, then *builds* each descendant by cloning and tests it literally: the tree, gracefulness, and one clean set per star whose removal is graceful. Failures: **0**.

* Stars: 5,718 descendants with a, b ≤ 30. The only pair not reached is (1, 4), for L = 1.
* Hooks: 2,683 descendants with a, b ≤ 24. Not reached, for L = 1 only: (5,1), (6,1), (7,1) and (a, 1) for a ≥ 10.
* Buildable line and rests: tested directly on the 548 descendants with both a, b ≤ 9 (stars) or ≤ 7 (hooks), L ≤ 4. Beyond that it is (d).

*Why the pattern goes on for all a, b.* Cones only go up in steps of 1 or 2. For L = 1: (2,2)ps covers every pair with an even entry and the other at least 2, (1,3)sp every pair with an odd entry ≥ 3, (1,6)sp every pair with an even entry ≥ 6. Left are (1,1), (1,2), (1,4); the first two have their own lines. ✓

**F(2; 1, 4).** 10 graceful lines, 6 buildable, 2 serve both stars, each only with an unclean ("02") pair. As stated.

**Three stars, one spare.** For each of (3,3,3), (3,3,4), (3,4,4), (4,4,4) I found a line marked s, p, p in some order, and here the line and rests can be buildable too. The four patterns are the four ways to be odd or even, so steps of 2 reach every triple ≥ 3; 325 built descendants to (9,9,9), 0 bad, none missed. For (2,2,2) no line of the 7 has own clean sets for all; the other five small triples have one. ✓ F(1; 2, 2) has a ps line and F(1; 2, 3) an sp line, which cover all a, b ≥ 2 with one spare. ✓

**H(1; a, 1).** For a = 3 to 11, no line gives A an own clean set *and* serves the two one-leaf dots by clean sets (any size) avoiding A's leaves. The write-up had a ≤ 8 and sets of at most 3. Buildable universal lines for a = 3, …, 11: 10, 9, 8, 3, 2, 4, 4, 5, 1. So this strand is really open.

**Three spares, L = 5 and 6 (a computer claim, `cover.py`).** I confirm buildable lines for L = 5: (1,2)sp, which covers every pair with an even entry; (1,3)cs, which covers (1, b) for b ≥ 3; and (1,1), (3,3) alone. For L = 6: (1,4)sp, and (1,1), (1,2), (1,3), (2,2), (2,3) alone. I did not search the larger base lines needed for two odd entries ≥ 3 (L = 5) or for odd entries (L = 6). Treat the sentence as checked by one program only.

## 4. The formula list

**Turning round, end bound, parity.** ✓ In the end bound the slots 0 and N are taken by c and v, which is where the "− 1" comes from. The lengths strictly between max(B, N−B) and N number min(B, N−B) − 1 and have at most i + a + 1 makers. The parity line is Σ(deg − 1)·slot, with deg c = 3 on slot 0. ✓

**Balance equation.** I derived it again and solved every matching with my own solver (`list.py`), for I = 0, 1, 2 spares.

* 38, 154 and 901 solution spaces. Those with N free have *no other* free unknown. Some with N fixed have one free unknown; none of these contains a line. The text's "hence a finite list" needs this: bounded lists give finitely many *linear systems*, and one formula in N each only because nothing else stays free.
* **Repair: why nothing new appears for large b.** `tail.py`: the largest fixed N is 11. For the spaces with N free, the slots 0, N, A, x, B and the spares are linear in N, and their last change of order is at N = 21. Beyond it, whether a formula gives a line depends only on N modulo 12. I scanned N to 120, so the list is complete for every b ≥ 2. ∎
* The families are exactly the 2 + 6 + 8 of the table, and every other line has b ≤ 5.
* Brute force with B allowed on *every* slot: b ≤ 40 for I = 0 and 1, b ≤ 20 for I = 2; no line off the list. My counts for b = 2 to 18 are the write-up's 10, 47 and 69.

Small print for the table: b ≥ 2 throughout; the bold line of core 2 starts at b = 4 (at b = 2, x and a spare would share slot 4), that of core 1 at b = 3.

**One spare fails for even b ≥ 6.** Exactly five families have b even: one of core 0 and four of core 1. I went through the five cases, with the edge sizes k = 5 (cases 2, 3), m = 2 (case 4) and k = 3 (case 5, where the lone "0" is needed). Every bracket named exists, has the length stated, and lies strictly between the two lengths of the pair. ✓ *Own test, by removal and not by rule T4* (`spare.cpp`): for b ≤ 200 the values with no line of F(1; 1, b) letting x peel, alone or with any other leaf, are exactly the even b ≥ 6.

**Two spares.** The bold line serves x alone for every even b ≥ 6. The pair of B-leaves on slots 3 and h + 1 is clean, and cloning it turns the line for b into the line for b + 2 (b = 6 to 100, 0 exceptions). So (d) settles buildability for all even b ≥ 6 from b = 6 alone.

*Also confirmed.* For even b from 6 to 200, x is served on the bold line only (**Observation**). For odd b ≥ 7, it is served on the bold line of core 1 and on quarter families. F(2; 1, b), 5 ≤ b ≤ 40: 4 buildable and 1 universal line for b even; 5 buildable and 2 or 3 universal for odd b ≥ 7.

## Suggested edits to the write-up

1. In (d), carry "k ≤ 2" into the second sentence and record the 7-dot failure for k = 3.
2. In (d), add the remark that p is clean alone iff q is, so the move is a true pair or two singles.
3. In §4, add the tail argument (last change of order at N = 21, period 12) and say that no unknown besides N stays free.
4. In "One spare is not enough", keep "v on 0" wherever it is quoted.

## How to run

```sh
cd tools/meet/referee/work_clone_A; O=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1
for p in lemma biglemma classes base small spare univ strand three3 edge; do g++ -O2 -march=native -o $O/$p $p.cpp; done
$O/lemma 11 10; for s in 0 1 2 3; do $O/lemma 12 0 $s & done; wait          # §1
for s in 1 2 3; do $O/biglemma $s 30 $((s*40+20)) & done; wait               # §1, random (uses the clock, counts vary)
$O/classes 10; $O/edge 9                                                     # classes T, N, B; three leaves; v off slot 0
grep ^star ../../../../src/f2/bases.txt > $O/s; grep ^hook ../../../../src/f2/bases.txt > $O/h
$O/base $O/s 30 9; $O/base $O/h 24 7; $O/small star; $O/small hook 1 2 3 4 5 6 7 8      # §2
$O/strand 3 4 5 6 7 8 9 10 11; $O/three3 1 0; $O/three3 3 5 1 1 1 2 1 3 3 3; $O/three3 3 6 1 1 1 2 1 3 1 4 2 2 2 3
python3 list.py 0 40; python3 list.py 1 28; python3 list.py 2 18; for i in 0 1 2; do python3 tail.py $i; done   # §4
$O/spare 200 20; $O/spare 100 6 odd; $O/univ 2 40
```
