# Referee report path_A: the path law, inheritance, the depth bound, the pathwidth argument (21 Dec 2026)

**Result.** All four main arguments hold. A buried dot takes a bare path of at most 2 dots; no move makes a buried dot special;
a live line obeys 4h ≤ 3r + 2; and no fixed bound on the number of waiting dots can work for all trees, in any class whose moves add at
most two leaves. I found no counterexample. Two closing sentences say more than the arguments give; both have a rewording below.

| # | claim | verdict |
|---|---|---|
| 1 | Path law, special places: the path grows for ever | NO GAP FOUND |
| 2 | Path law, everywhere else: at most 2 dots (facts (1)–(4), Steps 1–3) | NO GAP FOUND |
| 3 | "Why it matters": only a bare path of 3 or more is missing ⇒ live exactly when it hangs at a special place, every class | NO GAP FOUND |
| 4 | Corollary 1, handle certificate | NO GAP FOUND |
| 5 | Corollary 2, legs must be braided | first sentence NO GAP FOUND; second ("before the build has to turn to **another leg**") GAP REPAIRED, §3 |
| 6 | Inheritance: buried stays buried (steps 1–4), every class | NO GAP FOUND |
| 7 | Depth bound 4h ≤ 3r + 2, and 3h ≤ 2r + 2 in class T | NO GAP FOUND |
| 8 | "The picture of a build": spine, two caterpillars, at most two steps down | GAP REPAIRED: true, but the second caterpillar is not argued, and "paid for, dot by dot" should be "at least one dot elsewhere for every three", §5 |
| 9 | [WRITEUP §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/WRITEUP.md): at most w waiting ⇒ pathwidth ≤ w + 1, so every fixed w fails in every class | NO GAP FOUND; two cited facts replaced by short proofs, §6 |

Files read: [`PATHLAW.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/PATHLAW.md) and
[`WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/WRITEUP.md) in `src/mine`. No other report on them was read.
My code is [`pathA.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_path_A/pathA.cpp), written from
scratch. It never uses the sorted-gap rule: an insert is allowed when the new lengths are 1..M−1, each once, and nothing else.

## 1. What I ran

| check | range | exceptions |
|---|---|---|
| Path law, both directions (special: 5 dots deep; buried: never 3), every dot | every graceful line, 2 ≤ m ≤ 14; 73,547,332 lines and 1,029,662,648 dots at 14 | 0 |
| Inside the argument: (2), Step 1, (3), (4) on every first and second insert | same lines | 0 |
| Inheritance, on *every* one-leaf or two-leaf move between graceful lines, buildable or not | every graceful final line, 5 ≤ M ≤ 13; 7,116,234 single and 10,236,474 pair moves at 13 | 0 |
| Depth bound, both forms, every live line under every graceful final line | n ≤ 12; at 12, 23,734,984 live lines in A and 4,690,770 in T | 0 |
| Least possible maximum of waiting dots, every tree, against pathwidth by brute force | n ≤ 12, classes A and T | never below the pathwidth |
| Path law on random large lines | 1,217 lines met while growing by random moves to 40 and 120 dots; 1,280 found by annealing, 14 to 40 dots; 1,200 annealed with a gap under every bracket, 14 to 40 dots | 0 |
| Inheritance on random large lines | 1,021,678 plus 171,943 moves | 0 |

The third group of random lines was added because the first two hardly ever have a common gap, so they test only the end dots.
*Can the code fail?* Yes: with the common-gap condition deleted from "special", both checks report exceptions at once (214 and 24 at 7 dots).

## 2. The path law (claims 1–4)

I rebuilt each step. The places where a gap could hide:

* **Distances in both directions (Step 1).** A leaf put to the right of c lands where the first dot beyond h was. Put to the left, it
  pushes c one slot on and the count is the same. So "D slots from c to the first dot beyond h" is right on both sides, and a bracket over both c and h has length at least D + 1.
* **k = 0.** A gap under no bracket is an end gap, because the tree is connected. Then c is the opposite end, against (2).
* **(2).** Only c's own bracket can be the length-1 bracket at c. So d = 1, k₀ = m − 1, every old bracket was over g, and v was beside g. The common
  gap lies inside the old length-1 bracket, so v was on it.
* **(3).** "Shorter than D" implies "shorter than d", since D ≤ d. So such a bracket does not end at c either: c is a leaf.
* **Using Steps 1 and 2 twice.** For c, e, f they need only that c is not special in L₁, which is (2). Lengths below D do not change when e goes in,
  so (3) carries over from L₁ to L₂.

*The clash in Step 3, in one line.* In the order c … h′ [J′] e, everything that ties J′ to the rest must pass over h′ and stop before e. So the bracket of
length D − 1 has an end in J′. But a bracket shorter than D with an end in J stays in J, which has only D − 1 dots, so its length is at most D − 2.

Claim 3 needs one reading: the placed dots are *named* dots of the tree. Then the missing dots are a fixed bare path. No two of them can go
in together, because each leaf of a pair hangs on an old dot; so every remaining move is a single insert. Claim 4 is the same remark for three forced moves.

## 3. Braided legs (claim 5)

The first sentence is the path law read off a chain. The second does not follow as written. The move that interrupts need not be on another leg: while
the centre is not yet placed, the leg has a second, inner tip. I found no single-insert chain that does this (all path lines met in such chains to 14 dots,
[`legwording.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_path_A/legwording.py)), but the argument does not exclude it.

**Repair.** "A leg whose tip is not at a special place grows by at most 2 dots before some move places a dot elsewhere: on another leg, at the
centre, or at the inner tip of the same leg." Nothing later uses the stronger wording.

## 4. Inheritance and the depth bound (claims 6, 7)

**Inheritance.** The argument uses only this: the line is graceful before and after, and new leaves hang on old dots. The halfway line of a
pair is never used. So it covers classes T, N, B, A at once, and any larger class with those two properties. In step 2 the place g′
lies strictly between old dots, because old brackets pass over it, so it is still a gap once the new leaves are gone, even if both were
beside it. In step 3 "that place is beside v" survives for the same reason.

**Depth bound.** Two points to spell out. x₁ hangs on the buried dot itself, so by inheritance every x is buried when placed, and the
parent of every x is buried at the moment of the hanging. And two moves of the "one x alone" kind in a row place consecutive dots
x_i, x_{i+1}, so the second does hang on the dot just placed. The count is then h ≤ 2(j + 1) + j.

*How sharp.* Deepest missing branch below a buried dot seen on live lines with r dots missing, n = 12, against the bound:

| r | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| class A, seen / bound | 1/1 | 2/2 | 2/2 | 3/3 | 4/4 | 5/5 | 5/5 | 5/6 |
| class T, seen / bound | 1/1 | 2/2 | 2/2 | 3/3 | 3/4 | 4/4 | 4/5 | 4/6 |

So in class A the bound is reached for every r ≤ 7. It cannot be improved there.

## 5. The picture of a build (claim 8)

The spine is a subtree through the start edge: by inheritance a dot that is ever special is special when placed, and its parent was special just before.
The end dots form a caterpillar, by README §24, T6. The text only asserts the second caterpillar.

**Repair (the centre).** Follow the two dots {a, b} of the length-1 bracket while a common gap exists.

1. A common gap, once lost, never returns (inheritance, step 2). So follow from the start edge to the last line that has one.
2. After a move, either {a, b} is still the length-1 pair, or the new pair is {p, c} with c a new leaf hung on p ∈ {a, b} (inheritance, step 3).
3. So the pair changes just as the pair of end dots does under an end insert: one dot stays, and a new leaf on it replaces the other. Replaced dots
   never come back. The dots that stay form a path, and all others hang on it. That is a caterpillar containing the start edge. ∎

So the spine is two caterpillars that share the start edge. In 256 random builds, no dot ever special had a parent that was never special.

**Wording.** "Paid for, dot by dot, by the rest" suggests one for one. The depth bound gives h ≤ 3j + 2: one dot elsewhere can pay for three
on the leg (two in class T).

## 6. Pathwidth (claim 9)

The count is right. Halfway through a pair, only the dot just listed can be newly waiting, since a placed dot that has stopped waiting never
starts again. So the count is at most w + 1 at every moment, the start edge included. Nothing about gracefulness is used, only "at most two leaves per move".
With t leaves per move the same count gives w + t − 1; in class T it gives w.

Both cited facts are needed in one direction only, and both are short.

* **From the order to pathwidth.** Give the i-th listed dot v_i the bag {v_i} ∪ {dots waiting just before v_i is listed}. Each edge lies in the bag of its
  later end, and each dot is in consecutive bags. Bags have at most (w + 1) + 1 dots, so pathwidth ≤ w + 1.
* **Trees of every pathwidth.** Let T₁, T₂, T₃ have pathwidth ≥ k − 1 and be joined at a new dot z. Suppose all bags have at most k dots. Each Tᵢ
  fills some bag with k of its own dots, so that bag holds nothing else. Take the middle one of these three bags, say that of T₂. The other two
  trees and z together are connected and miss T₂, and they have dots in bags on both sides, so they have one in the middle bag too. Contradiction. So the
  pathwidth is ≥ k.

The sizes 2, 7, 22, 67, 202 are right for this construction. That these are the *smallest* such trees is **Classical** (tree pathwidth: Ellis, Sudborough,
Turner 1994, the source named in the worker's code), is not needed, and deserves a credit where it is stated. I quote both references from memory and did not open them.

**Two remarks.**

* The same argument rules out every fixed bound on *buried* waiting dots. A line has at most 4 special dots, so at most b buried ones waiting means at
  most b + 4 waiting, hence pathwidth ≤ b + 5. The worker's table leaves "at most 4 buried dots wait" with no known killer; this says one exists.
* **Observation** (all trees, n ≤ 12). In class A the least possible maximum is 1 for every caterpillar and 2 for every tree of pathwidth 2, except
  S(2,2,2,2,2) on 11 dots, which needs 3. This confirms that kill and rule W to 12 dots with separate code. The loss of one in "pathwidth − 1" was
  never seen.

## 7. Not checked

The searches on large trees in `src/mine` (rule M on S(4,12,12), Sep4, S(12,12,12,17)), the rates in §1–2 there, and the literature.

## 8. Commands

```sh
cd tools/meet/referee/work_path_A
g++ -O2 -march=native -fopenmp -o pathA pathA.cpp
for m in $(seq 2 14); do ./pathA law $m; done          # 14: 3 min on 4 threads
for m in $(seq 5 13); do ./pathA inherit $m; done
for n in $(seq 3 12); do ./pathA live $n; ./pathA wait $n; done
for s in 1 2 3 4; do ./pathA rnd $s 60 40; ./pathA rnd 1$s 4 120; done
for s in 21 22 23; do ./pathA common $s 400; done
python3 legwording.py
```

---

# Second job: the two-stars lemma and the one-dot reduction (21 Dec 2026)

**Result.** Both arguments hold. If v carries exactly two stars plus spares, no graceful line lets a leaf of each star peel alone. A line that is good for a
dot f gives universal lines for every larger number of leaves on f and of spares. One illustration is misdescribed: the example said to have *five* stars has **four**.
The lemma stops at two stars: with **three** it fails at 12 dots.

| # | claim in [`src/pieces/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pieces/WRITEUP.md) | verdict |
|---|---|---|
| 10 | Two-stars lemma, §4, steps 1–8 | NO GAP FOUND |
| 11 | "Sharp: with five stars of one leaf it fails at 11 dots", and no other line of that size | the line is right and is the only one; "five" is **FALSE**: it has four stars of one leaf (on slots 1, 5, 6, 10) and two spares (4, 9). GAP REPAIRED by the number |
| 12 | One-dot reduction, §5, steps 1–4 | NO GAP FOUND; three points written out in §11 |
| 13 | Last remark of §5: a smallest counterexample to U has no f with two or more leaves for which T minus one of them has an f-good line | NO GAP FOUND (one twin step on that line would give T) |

I did not read any other report on these items. My code is
[`stars.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_path_A/stars.cpp), from scratch. "Peels alone" is tested by taking the leaf out,
closing up and looking at the lengths; buildable, universal and f-good are computed from their definitions.

## 9. What I ran

| check | range | exceptions |
|---|---|---|
| Two-stars lemma, every graceful line of every such tree | 5 to 19 dots; 68,642 lines at 19, in 25,428 of them exactly one star has a leaf that peels alone | 0 |
| The same question for any number of stars on v | every line, 7 to 13 dots | fails first at 11 (four stars, 1 line), then 12 (5 lines), 13 (23 lines); all of these have three or more stars and are buildable |
| One-dot reduction: from every f-good line, three steps (twins on f, with and without a spare in between); after each, universal and f-good tested afresh | every buildable line with 2 or more spares, 6 to 12 dots; at 12, 15,843 pairs (line, f) and 130,638 steps | 0 |
| Negative control: drop "after which y still peels alone" from (b) | 9 dots | 70 exceptions, so the condition is needed and the test can fail |

My line counts from 7 to 15 dots add up to 13,527, the worker's number. My table of (T, f) with an f-good line at 12 dots is 713 of 737, 255 of 259,
87 of 90, 32 of 32 for 1 to 4 leaves on f, equal to the worker's.

## 10. The two-stars lemma

* **Step 1** is the hinge: the slots 1..N and the lengths 1..N are each used once, and a neighbour of v uses the same number for both. So the slots left
  for star leaves are the lengths left for star brackets.
* **Step 3.** With both u's left of y₂, every dot right of y₂ is a leaf and has one bracket. A bracket over y₂ needs its own such dot, and two brackets cannot share one.
* **Step 4** uses u₁ ≠ e₁, which holds because v–u₁ and u₁–y₁ are different brackets and so have different lengths.
* **Step 5.** Neither yᵢ nor eᵢ is the slot of a neighbour of v, since both are in Z. So "x > yᵢ iff x > eᵢ" does clear the whole interval, whichever end is lower.
* **Step 6** needs both u's right of both y's. This is the first line of step 5.
* **Steps 7, 8.** In the order of Z, numbered from 0, yᵢ has rank rᵢ and eᵢ has rank z − 1 − rᵢ. Both rank intervals have the centre (z − 1)/2, so one contains the other.
  On the larger one, slot = rank + constant. Hence y₁ + e₁ = y₂ + e₂, that is u₁ = u₂. The case yᵢ = eᵢ causes no trouble.

**How far it goes.** Two of *three* stars can both be served by single peels, first at 12 dots: 0-11 0-10 2-11 1-9 0-7 0-6 0-5 0-4 3-6 6-8 0-1. The stars sit on slots 1 (leaf 9), 6 (leaves
3, 8) and 11 (leaf 2). So the word "exactly" in the lemma matters. In all lines found to 13 dots only two stars are served by single peels, never three (**Observation**).

## 11. The one-dot reduction

Three points the text leaves to the reader. None is a gap.

* **"Peels alone" and "peels in a pair" in (b) must mean with the rest buildable**, as (a) says for y. It carries over: L⁺ − l is L − l with a twin beside y, one single insert away from a buildable line. The same holds for L⁺ − p − q.
* **y is not in the pair.** This is implied by "after which y still peels alone", and the sibling lemma needs it.
* **Symmetries (step 3).** A symmetry σ of T fixing f moves the leaves of f among themselves. Let it fix y′; it is then a symmetry of the larger tree. If w has no usable leaf of its own but σ(w) has one, that serves w, since leaves on one dot
  can be exchanged. All leaves of f are served by y for the same reason. This is why the symmetries in (b) must fix f.

A true pair also stays true. If p came to peel alone from L⁺, then y′ would peel alone from L⁺ − p (the order of lengths is kept), so L − p would be graceful already.
The argument does not need this, because universal allows any pair.

*Dependence.* Claim 12 rests on the sibling lemma of README §28 in its buildable form, which has its own two referees. It adds one step: y peels alone after the pair on the *new* line. That
is the sibling lemma applied to L − p − q, and I agree with it.

## 12. Not checked

The Observations of `src/pieces` (layers, coverage, depth, F(j; a, b)), its correction to README §28, and the literature.

```sh
cd tools/meet/referee/work_path_A
g++ -O2 -march=native -fopenmp -o stars stars.cpp
for n in $(seq 4 18); do ./stars two $n; done          # n + 1 dots
for m in $(seq 7 13); do ./stars many $m; done
for m in $(seq 6 12); do ./stars onedot $m; done; ./stars onedot 9 nopair      # the last is the negative control
```
