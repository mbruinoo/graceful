# Referee A: universal lines, the tight family, the sibling lemma, two legs of length 2

Items refereed: sections 1, 3 and 4 of [`src/laststep/WRITEUP.md`](../../../src/laststep/WRITEUP.md). I did not read `sib_B.md` or `work_sibB`.

| # | Item | Verdict |
|---|---|---|
| 1 | Universal implies LAST(2) | **NO GAP FOUND**, read as a statement about all trees up to a size (not tree by tree) |
| 2a | §3: the lines for F(2; 1, b) are graceful and every kind of leaf peels, b = 3 and all b ≥ 5 | **GAP REPAIRED** (one line: the pair is a true pair) |
| 2b | §3: what is left can be built (the write-up only checks b ≤ 30) | **GAP REPAIRED**: argued below for all sizes, so these lines are universal for b = 3 and all b ≥ 5 |
| 3a | Sibling lemma, as stated (graceful lines) | **NO GAP FOUND** |
| 3b | Used for buildable lines, classes T, B, A | **GAP REPAIRED** (two steps are missing from the text) |
| 3c | Used in class N | **FALSE**, smallest at 5 dots. The write-up claims class A only |
| 3d | A *universal* line stays universal under the stated condition (summary item 6, §5 "the easy half") | **FALSE**, smallest at 6 dots, and at 7 dots with two spares. True for *par-universal* lines |
| 4a | Two legs of length 2: both tips never peel alone | **NO GAP FOUND** |
| 4b | "It is why two-leaf moves cannot be avoided in any universal line" | **FALSE** at 7 dots. True for *par-universal* lines |

One addition: universality survives a new spare on the far end, so only trees with exactly two spares matter (item 1).

## Definitions, read from the code

From `moves()` in [`src/whyend/lines.cpp`](../../../src/whyend/lines.cpp), and `cut`, `grow` in [`src/laststep/shard.h`](../../../src/laststep/shard.h):

* A single insert is allowed iff the new line is graceful (sorted gap). It belongs to all four classes.
* A two-leaf move goes between graceful lines of m and m + 2 dots, with neither halfway line graceful (a *true pair*), and neither new dot hangs on the other. All are in A. It is in B if some halfway line has one doubled length D and one missing length M. It is in N if moreover M = D + 1, the first leaf has length D there and the second ends with length D + 2.
* v is on slot 0 and never covered. *Buildable* means reached from one edge by such moves. *L − y graceful* is weaker.
* `univ.cpp` tests "peels last" with **buildable** remainders, as §1 says. `sib.cpp` tests only **graceful** remainders.
* Symmetries are those of the rooted tree (T, v). They must fix v, or relabelling would take v off slot 0.
* Two leaves of one dot are alike, so par-universal implies universal.

**Own check.** [`work_sibA/sibA.cpp`](work_sibA/sibA.cpp) works the other way round from the author's code. It lists every graceful line, then decides buildability per class from the top down by peeling. All rooted trees and all graceful lines to 12 dots (1,112,032 lines at 12), about 60 s. It agrees with the write-up: 286 of 286 rooted trees with two or more spares have a universal line at 11 dots, 719 of 719 at 12, and exactly one has no par-universal line at 12.

## 1. Universal implies LAST(2)

*Precisely.* Suppose every (T, v) on at most n dots with at least two spares has a universal line in class A. Then for every such T and every leaf y such that v has at least two spares other than y, some class-A chain adds y in its last move, with v on slot 0 throughout.

* *y not a spare.* Some image σ(y) peels last from L, with σ fixing v. Put dot t where σ(t) was. This is the same picture with other names, so it is still buildable and v is still on slot 0. Now y peels last, and its partner z becomes σ⁻¹(z). ✓
* *y a spare.* T − y still has two spares, so the hypothesis **for T − y** gives a buildable line. The far-end insert is a single insert in every class. ✓

So the implication uses the smaller tree as well; a universal line of T alone does not settle the spares. The bound n ≤ 15 carries over unchanged. Check: 0 of 2,033 (T, v, y) cases lack such a line at 12 dots, 0 at every smaller size.

*Wording.* The summary says "*every* leaf"; the definition leaves out the spares.

**Addition: a new spare on the far end keeps a line universal, in each class.** *The new bracket is the longest and passes over every other dot. For every leaf l, taking l out before or after adding the spare gives the same line, and the same for pairs. One more longest length changes no doubled or missing length. The alikeness of the other leaves does not change.* ∎ Check: 266,518 steps over the four classes, 0 failures. So "every tree with at least two spares has a universal line" follows from the case of exactly two. It also gives an infinite family from every universal line, so "the first infinite family with universal lines" in §3 needs a narrower wording.

## 2. The lines for F(2; 1, b)

**b even, n = 2h + 1.** Steps 1 to 3 are right. The named slots are distinct for h ≥ 5. I redid the count of step 3 slot by slot: the leaf on 1 gives 2h−5, those on 4..h−1 give 2h−7..h−2, those on h+2..2h−5 give h−4..3, and the one on 2h−3 gives 1. The other six are 2h−2, 2h−3, 2h−6, 2h−4, h−3, 2. Together they are 1..2h−2 once each, also at h = 6 where one block is empty.

**b odd, n = 2h, h ≥ 5.** The write-up gives only the lengths. I did the same count and it is right.

**Missing step, repaired.** The definition asks for a *true* pair. It is one. Let A–x be the bracket of length h − 2.

* It passes over the first leaf of the pair (slot 3, or 2 for b odd), whose own bracket is longer (2h − 5). So that leaf does not peel alone.
* It does not pass over the second (slot h + 1, or h), whose own bracket has length h − 3. So that leaf does not either.

**The rest can be built, all b** (replaces the check to b ≤ 30). Two caterpillar lines, every slot not named being a leaf of B:

* K(n), n ≥ 8: v 0, c n−1, B n−3, A 2, spares n−2 and n−5.
* J(n), n ≥ 6: v 0, c n−2, B n−3, A 1, spares n−1 and n−4.

1. *Both are graceful.* K: v gives n−1, n−2, n−5; A–c gives n−3; B–c gives 2; B's leaves give n−4, then n−6..3, then 1. J: v gives n−2, n−1, n−4; A–c gives n−3; B–c gives 1; B's leaves give n−5..2.
2. *One leaf at a time.* K(n) without slot 3 is K(n−1) for n ≥ 9. J(n) without slot 2 is J(n−1) for n ≥ 7. Both ends are graceful, so each step is a single insert.
3. *The bottom.* K(8) comes down to one edge by taking out slots 3; then 1 and 2; then 1 and 3; then 1, each time in the new numbering. J(6) comes down by 2, 1, 1, 1. Every line on the way is graceful.
4. *b even.* L − x is K(2h). L without the pair is graceful by step 3 of §3, and taking x out of it (now on slot h−1) leaves K(2h−2).
5. *b odd.* The same, with J(2h−1), x on slot h−2, and J(2h−3).

So L − x and L − pair are buildable in class A. ∎ Check: every identity for b = 3 and 5 ≤ b ≤ 600 ([`work_sibA/tightA.py`](work_sibA/tightA.py)).

**Result.** These lines are universal for b = 3 and all b ≥ 5. The trees with b = 1, 2, 4 have 8, 9 and 11 dots, and my enumeration finds universal lines there. With the far-end spare, **F(j; 1, b) has a universal line in class A for all j ≥ 2 and b ≥ 1.** The repair is mine and needs a second reader before it counts as Proved.

## 3. The sibling lemma

**As stated: no gap.** Here "peels" means the rest is graceful.

* *Step 1* is the port lemma. The gap is at slot 1 or later, so v is not covered.
* *Step 2.* Taking l out keeps the other brackets in order of length, and y stays under the same brackets. A dot other than y₂ and y cannot separate them, so y₂ is beside y in L⁺ − l. Since w carries y, w is not a leaf (n ≥ 3), so l ≠ w. ✓
* *Step 4, "only if".* The text says "exactly when that gap is a port". Written out: suppose L − p − q + y₂ is graceful. The slots of y and y₂ are neighbours, so any third bracket passes over both or neither. Rule T1 for y₂ (length d + 1) then gives rule T1 for y (length d). ✓

Check: all 1,053,960 steps on every graceful line to 12 dots, w = v included; 1,546,180 pairs {p, q}; 0 violations.

**The condition.** The lemma alone states no condition for universality, and §4 never writes one down. It should read: *each leaf-carrying dot w′ ≠ v has a leaf l that peels last alone, or in a true pair {l, q} such that y peels alone from L − l − q.* With it, par-universality is kept. My counts show it is also necessary: in class A 125,997 of 129,692 steps satisfy it, and exactly those are kept. Smallest loss without it: `(([]())(((()))))` on 8 dots, brackets 0-7 0-6 2-7 1-5 4-7 1-3 5-6, y on slot 4.

**From graceful to buildable: two missing steps, repaired.** "All moves are single inserts" covers L⁺ itself, but not the peels from it.

1. *Single peels.* L⁺ − l is L − l with y₂ put in by a single insert, so it is buildable when L − l is. L⁺ − y and L⁺ − y₂ are both the line L. For a pair, L⁺ − p − q is L − p − q with y₂ put in. It is **not** needed that L − p − q − y be buildable.
2. *The pair is still a legal last move.* Let H = L − p be the halfway line and d the length of y's bracket in L. Write under each length how many brackets have it.
   * In H, brackets shorter than y's end up at lengths ≤ d − 1, longer ones at lengths ≥ d.
   * Adding y₂ moves the longer ones up by one, leaves the shorter ones and y's alone, and adds y₂ itself. y₂ has length d + 1 if y's bracket does not pass over p, and d if it does.
   * In both cases the row of counts for H + y₂ is the row for H with **one extra 1 put in at place d**.
   * A row of all 1s stays all 1s, and any other row stays other. So true pairs stay true pairs (class A).
   * A row with a single 2 and a single 0 stays one. So a one-band line stays a one-band line (class B). ∎

**Class N: FALSE.** The extra 1 can fall between the neighbouring 2 and 0, and then the move is no longer a near-miss. Smallest: tree `(([])()())`, 5 dots, brackets 0-4 0-3 2-4 0-1, y on slot 2, pair on slots 1 and 3. Par-universality is first lost at 6 dots, `(([](()())))`, brackets 0-5 1-5 1-4 3-5 1-2, y on slot 3. To 12 dots it is lost in 2,703 of 63,163 steps, although the condition holds in all of them. In T, B and A it is never lost when the condition holds.

**"Universal" does not carry over: FALSE, in every class.** Doubling y breaks symmetries. A leaf that was served only because it looked like y no longer looks like it.

* Smallest with two spares, 7 dots: T = `(([])()()(()))`, brackets 0-6 0-5 0-4 2-5 1-3 0-1.
* The two tips are on slots 2 and 3 and are alike in T. The tip on 3 peels alone, the one on 2 does not peel at all, and L is universal.
* Put y₂ beside slot 3. The two legs are now different, and the tip on slot 2 is still stuck. L⁺ is not universal.
* With one spare the same happens at 6 dots (brackets 0-5 0-4 2-5 1-3 0-1).
* In class A to 12 dots: 6,281 of the 145,300 universal steps that satisfy the condition (served up to symmetry) are lost.

*Repair.* Say "par-universal" throughout, or ask that the condition serve every leaf up to those symmetries of (T, v) that also fix w. This matters for the plan in §5: "the easy half" needs a par-universal line of T, and `(()()((())(())(())(())))` on 12 dots has none.

**The 95 %.** `sib.cpp` counts par-universal lines with graceful remainders, not the definition of §1. The two do differ on single lines (2,284 lines to 12 dots). The headline does not change: with buildable remainders I also get 1,083 of 1,135 pairs (T, w) at 12 dots with exactly two spares. My step count with graceful remainders is the write-up's 130,474. I did not recompute its 126,335.

## 4. Two legs of length 2

*Precisely.* T is v with exactly two legs of length 2 and any number of spares, and nothing else. On a graceful line with v on slot 0, the two tips do not both peel alone.

I checked the seven steps by hand and found no gap. Points I pressed on:

* *Step 1:* a dot on v at slot s has length s, so the two tips' slots and the two tips' lengths are the same two numbers. This uses v on slot 0 and no other branch.
* *Step 2* uses both peels, one for each half.
* *Step 6:* the only dots besides the tips are v, u₁, u₂ and spares, and u₂ lies beyond y₁. So "nothing lies between" is complete. Its first sentence (v–u₂ passes over y₁) is not used.
* *Step 7:* for y₂ ≥ 2 the bracket from 1 to y₂ + 1 passes over y₂, against step 2. ✓

Check: all 105 graceful lines of these trees to 12 dots, 0 violations. **Each hypothesis is needed**:

| dropped | both tips peel alone on |
|---|---|
| v on an end | `((())(()))`, 5 dots: 0-4 0-3 1-3 1-2, v on slot 3 |
| no other branch | `((())(())(((()))))`, 9 dots: 0-8 0-7 0-6 1-6 3-7 5-8 2-4 2-3 |
| exactly two legs | four legs and two spares, 11 dots: 0-10 0-9 2-10 1-8 0-6 0-5 0-4 3-6 5-7 0-1 |

**The closing remark is FALSE for universal lines.** The two tips are alike, so a universal line has to serve only one. The 7-dot line above (0-6 0-5 0-4 2-5 1-3 0-1) is universal by single peels alone, and by the far-end spare there is such a line for every larger number of spares. The remark is right for par-universal lines. That pairs are needed for universal lines too is true, but for another reason: `(()()(())((())))` on 8 dots has no line on which every kind of leaf peels alone (**Observation**, my enumeration; 239 of 719 rooted trees at 12 dots).

## How to run

```sh
cd tools/meet/referee/work_sibA
g++ -O2 -o sibA sibA.cpp && ./sibA 11      # 7 s; ./sibA 12 takes about 60 s
python3 tightA.py 600
```
