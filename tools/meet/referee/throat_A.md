# Referee A: the survival rule and the throat lemma

**Result.** Both arguments hold for all sizes once one line is added. The throat lemma is better than written: it holds in all four classes T, N, B and A. The summary around it says too much:
*universal* and *par-universal* can both be lost at a throat step, *par-universal* first at 8 dots, when w is itself a leaf. A one-line condition repairs that, and it is what makes the step repeat.

Items refereed: §2 and §3 of [`src/bareleaf/WRITEUP.md`](../../../src/bareleaf/WRITEUP.md). I did not read `throat_B.md` or `work_throatB`.

| # | Item | Verdict |
|---|---|---|
| 1a | Survival rule, graceful sense | **NO GAP FOUND** |
| 1b | Survival rule, "the rest is buildable" | **GAP REPAIRED** (not discussed in the text; two lines) |
| 1c | Nested rule | **NO GAP FOUND**; the gloss "lie one inside the other" is true of leaves, not of brackets |
| 2a | Throat lemma, steps 1, 2, 3, 5 | **NO GAP FOUND** |
| 2b | Throat lemma, step 4 (pairs) | **GAP REPAIRED**: it uses the survival rule for leaves the rule does not speak about |
| 2c | Buildable form in class A | **GAP REPAIRED**; true in T, N and B as well |
| 2d | A par-universal line stays par-universal | **FALSE**, smallest at 8 dots, 9 dots with two spares. True if w is not a leaf. **GAP REPAIRED** otherwise |
| 2e | A universal line stays universal ("nothing is lost", headline 4) | **FALSE**, smallest at 7 dots, 9 with two spares. The body of §3 does say a symmetry can be lost |
| 2f | Corollary: any caterpillar can be hung on w | **NO GAP FOUND**, with "universal relative to w" as defined there |

## Definitions, read from the code

From `moves`, `cut`, `preds`, `isU` in [`bl.h`](../../../src/bareleaf/bl.h) and from [`throat.cpp`](../../../src/bareleaf/throat.cpp):

* v is on slot 0 and is never taken off; "leaf" means a leaf on slot 1 or later.
* *Peels alone* means L − l is **graceful** (`cut`). *Peels last* means the rest is **buildable** in class A, alone or in a true pair. `isU` uses the second; `throat.cpp` uses the first for the peels of the new line, and only the starting line is tested with the second.
* A *true pair* {p, q}: L − p − q graceful, neither L − p nor L − q graceful, neither dot hangs on the other.
* *Throat*: a gap g with every bracket over it. *Beside*: w is on slot g − 1 or g, the next dot on either side.
* *Universal*: each orbit of non-spare leaves under the symmetries of (T, v) has a leaf that peels last. *Par-universal*: each dot x ≠ v that carries a leaf has one.

**Own check.** [`thA.cpp`](work_throatA/thA.cpp) lists every graceful tree line and decides buildability per class by taking leaves off. Inserts are found by testing lengths, not by the port rule.
All lines on up to 12 dots, so results up to 13. It is an all-lines test: lines that cannot be built are included.

## 1. The survival rule

**Restated.** *L is a graceful line on m ≥ 2 dots. y is hung on a dot w at gap g so that L⁺ is graceful. l is a leaf of L with l ≠ w (l = y does not arise: y is not in L). Suppose L − l is graceful. Then L⁺ − l is graceful iff exactly one holds: g lies under l's bracket; l lies strictly under y's bracket.*

* *l ≠ w is needed*, since w is no longer a leaf in L⁺. The write-up has it.
* *Step 1.* The lemma of README §25 gives the order. l keeps its place relative to every old end, so the same old brackets pass over it. ✓
* *Step 2.* Old brackets already meet T1 for l, so only y's is left to test. T1 needs L⁺ graceful, which holds. ✓
* *Step 3.* With k brackets over g, y gets length m − k. The k over it end up longer, the others stay below m − k. ✓ This includes k = 0, a gap at an end.
* Nothing uses v or slot 0.

**NO GAP FOUND.** Check: 9,928,362 cases, 0 exceptions. On random lines of [40 and 100 dots](work_throatA/big.py): 44,511 cases, 0 exceptions.

**Converse, not stated and needed in §3.** *A leaf l ≠ w that did not peel alone from L does not peel alone from L⁺.* By T1 some old bracket is on the wrong side: longer than l's and not over l, or shorter and over l. An insert changes neither fact. ∎ Check: 0 exceptions.

**Buildable sense (1b).** If L − l is buildable in a class and L⁺ − l is graceful, then L⁺ − l is buildable in that class: y peels alone from L⁺ − l, because removing l and y in either order gives L − l, which is graceful. So L⁺ − l is L − l plus one single insert, legal in every class. With the rule above, the iff holds in the buildable sense for a leaf that peeled in that sense.
The *converse* line does **not** carry over. L − l can be graceful but not buildable while L⁺ − l is buildable: 12,824 cases to 13 dots, for instance brackets 0-8 0-7 0-6 1-6 3-7 1-4 0-2 4-5, y at gap 4 on slot 6, l on slot 8.

**Nested rule.** T1 read twice; holds. The leaves, by falling bracket length, each lie under all longer ones' brackets. The *brackets* need not be nested: 0-6 0-5 1-5 2-5 4-6 2-3 on 7 dots has leaves on 1 and 4 that both peel alone, with crossing brackets 1-5 and 4-6. One word would fix the sentence.

## 2. The throat lemma

**Restated.** *L is a graceful line on m ≥ 2 dots, v on slot 0, with a throat g; w is on slot g − 1 or g. L⁺ is L with a leaf y of w at g. Then (i) L⁺ is graceful and L⁺ − y = L; (ii) each leaf l ≠ w that peels alone still does; (iii) each true pair is still a true pair, and w is in none; (iv) the gap between w and y is a throat. If L, or the rest after a peel, is buildable in class X, so is L⁺, or its rest, for X = T, N, B, A.*

w ≠ v is not needed for this; it only keeps y from being a spare. If w = v, the throat is the first gap and L is a star.

* *Step 1.* Holds. g ≥ 1, so v stays on slot 0.
* *Step 2.* Holds, also when l is the *other* dot beside the throat. Then l is a leaf on w with the bracket of length 1; closing its slot merges two gaps, every other bracket passes over the merged gap, and w is still beside it.
* *Step 3.* Holds. If w is a leaf, no other bracket ends on it, so each one over the gap passes strictly over w. T1 is met, and a leaf that peels alone is in no true pair.
* *Step 4.* **The gap.** "Neither p nor q peels alone from L⁺, by the survival rule": the rule speaks only of leaves that peeled alone *before*, and p and q did not. The converse in §1 above is what is needed. **Repair: cite that line.** The rest of the step holds: p, q ≠ w by step 3, so w is still beside the gap of L − p − q.
* *Step 5.* Holds. Each old bracket passes over y's slot, hence over both gaps beside it, and y's own covers the one towards w.

**Buildable form and classes.** The text argues class A. For the others, a pair must also stay in its class. It does. Take a halfway line H = L − p. All its brackets pass over the throat, so putting y in moves every length up by 1 and adds a 1. A doubled D and a missing M become D + 1 and M + 1. The first leaf's length and the second's go up by 1 too, so the near-miss conditions (M = D + 1, first leaf D, second D + 2) are kept.
So the lemma holds in N, where the sibling lemma of README §28 fails. ∎

Check: 60,358 steps from all 30,179 lines with a throat on up to 12 dots; 108,237 single peels and 55,172 true pairs. 0 violations in any class, no new single peels or pairs, and no pair changed class. The 40- and 100-dot test had 680 throat steps and no violation, but met no true pair, so it does not test (iii).

### Universality

**Par-universal can be lost: FALSE as an unconditional claim.** Suppose w is a leaf on x and is the only leaf of x that peels last. After the step w is no longer a leaf, and x may keep a sibling of w that is stuck.

* Smallest, 8 dots: 0-7 0-6 1-6 3-7 2-5 3-5 4-5, throat between 4 and 5, w on slot 4. Dot 5 carries leaves 2 and 4. Leaf 4 peels alone; leaf 2 is stuck, because the longer 3-7 does not pass over it. Hang y on w, and dot 5 has only the stuck leaf.
* With two spares, 9 dots: 0-8 0-7 2-8 0-5 2-6 1-4 2-4 3-4, w on slot 3.
* To 13 dots, class A: 480 of 24,465 par-universal steps are lost (100 of 5,418 with two or more spares). In all of them w is a leaf.

*In the author's words, this is "a symmetry that w had":* w and its sibling were alike, and are no longer. So the sentence in §3 is right for universal lines, but "say par-universal instead", the repair that worked for siblings, does **not** work here without a condition.

**Repair, par form.** *Let L be par-universal with a throat beside w ≠ v. If w is a leaf on a dot x ≠ v with other leaves, ask that one of those others peels last too. Then L⁺ is par-universal, and the condition holds again for (L⁺, w) and for (L⁺, y).*

1. A dot other than w keeps its leaves, except that x loses w; by the condition it still has one that peels last, and by the lemma that leaf still does.
2. w carries y, which peels last because L is buildable.
3. *Next step on w:* w is not a leaf now, so there is no condition.
4. *Next step on y:* y is a leaf on w. If w has other leaves, it had them in L, and L was par-universal, so one of them peeled last. It still does. ∎

Check: 23,985 of the 24,465 steps meet the condition and all are kept; the other 480 are exactly the ones lost.

**Universal can be lost.** Smallest, 7 dots: 0-6 1-6 1-5 0-3 2-4 2-3, w on slot 3; with two spares the same line with two spares added, 9 dots. My count is 1,134 of 26,033 universal steps to 13 dots; the write-up has 1,130 of 26,032. Both differences are explained:

* I count the step from the single edge, which the author's program leaves out.
* `throat.cpp` counts a leaf of L⁺ as served when the rest is only graceful. In 4 cases (2 with two or more spares) the rest cannot be built. By the definition of *universal* these 4 are lost: "24,902 stay universal" should be **24,898**. The first is on 12 dots: 0-11 0-10 0-9 3-11 0-7 4-10 1-6 4-8 2-5 4-6 4-5, w on slot 5.

So headline 4, "a first leaf on w goes in there and nothing is lost", should read "and no peel is lost". Universality can be.

### Does it repeat? The corollary

**Yes.** After each step both dots beside the new throat are w and y, whichever side w was on. So the next leaf may go on w (y becomes an ordinary leaf) or on y. That order builds exactly the caterpillars with a spine starting at w: the side leaves of a spine dot first, its successor last.

*Universal relative to w is kept, written out.* A symmetry σ of (S, v) that fixes w extends to S + y by fixing y. For an old leaf l ≠ w, some such σ takes l to a leaf l′ that peels last. l′ ≠ w because σ fixes w, so l′ still peels last by the lemma. y itself peels last. So L⁺ is universal relative to {w, y}, hence relative to whichever is used next. ∎ If w is itself a leaf of S, it does not have to be served, since it stops being one.

One silent point: if w is a spare, then L is a star and the new tree has one spare fewer. The statement still holds.

Check: 24,676 steps from relatively universal lines, all kept. Every caterpillar word from every such line, results to 13 dots: 60,044 caterpillars, all end on a buildable universal line. The condition is sufficient, not necessary: 24,899 steps keep universality.

## What to change in the write-up

1. Add the converse line to the survival rule and cite it in step 4 of the throat lemma.
2. Headline 4: "no peel is lost" for "nothing is lost". In §3, state the par form with its condition.
3. 24,898 and 1,134 for 24,902 and 1,130, or say that rests are only tested to be graceful.
4. Optional: the lemma holds in class N too.

Items 1 to 3 of this list rest on my own repairs, which need a second reader before they count as Proved.

## How to run

```sh
cd tools/meet/referee/work_throatA
g++ -O2 -march=native -o thA thA.cpp && ./thA 11     # 3 s; ./thA 12 takes 17 s, ./thA 13 about 2.5 min
python3 big.py 40 400; python3 big.py 100 60; python3 nest.py
```

Any line starting with `BAD` is a violation; none is printed. Lines with `LOST` are the counterexamples above.
