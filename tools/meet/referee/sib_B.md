# Referee sib_B: the all-sizes arguments of `src/laststep/WRITEUP.md`

**Result.** The peel arithmetic is right everywhere: the sibling lemma, the lines of F(2; 1, b) and the two-leg fact all survive, and the family gets
better than it was. What was "checked for b ≤ 30" (that the rest can be built) has a short argument for every b, written below. Two sentences
around them do not survive, both for the same reason: *universal* is defined up to symmetry, and symmetry is not kept when a leaf is doubled. Doubling a
leaf in a universal line can give a line that is **not** universal, smallest case 7 dots with two spares, 6 with one.

| item | verdict |
|---|---|
| (1) universal ⇒ LAST(2) | **NO GAP FOUND**, read over all trees; two wording points |
| (2) §3, the lines are graceful and every kind of leaf peels | **NO GAP FOUND** |
| (2′) §3, they are *universal* for every b ("first infinite family with universal lines") | **GAP** as written (buildable rest only checked, b ≤ 30); **GAP REPAIRED** for b = 3 and all b ≥ 5; "first" is **FALSE** |
| (3) §4, sibling lemma, four claims and the pair condition | **NO GAP FOUND** (one half-line to add: the pair stays a *true* pair) |
| (3′) universality carries over under the stated condition (finding 6) | **FALSE** for universal, smallest with two spares `(([])()()(()))`, 7 dots (6 with one spare); **GAP REPAIRED** (par-universal, or orbits that fix w) |
| (4) two legs of length 2: never both tips alone | **NO GAP FOUND** |
| (4′) "two-leaf moves cannot be avoided in any universal line" | **FALSE**: one spare on 6 dots already, two spares on 7 dots; true for par-universal lines of these trees |

The text refereed is [the write-up](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/laststep/WRITEUP.md). My code is in
[`work_sibB/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_sibB) and shares nothing with `src/laststep`. I did
not open any other referee report on these items.

## 0. Definitions, read from the code

From `moves` in [`lines.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/whyend/lines.cpp) and
[`univ.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/laststep/univ.cpp). v is on slot 0 on every line and is never taken off.

* **Single** (all four classes): a leaf at a sorted gap. Read backwards: L − y is graceful (rule T1).
* **True pair** {p, q}: L − p − q is graceful, both hang on old dots, and *neither* L − p nor L − q is graceful. In A any true pair is a move; in B one halfway
  line has one length doubled and one missing; in N also the missing one is the doubled one plus 1, and the two new brackets are the doubled length and that plus 2.
* **Buildable**: reached from the edge by moves of the class.
* **y peels last from L**: L is buildable, and L − y is *buildable*, or L − y − z is *buildable* with {y, z} true.
* **universal**: every orbit of non-spare leaves under the symmetries of (T, v) has a member that peels last. **par-universal**: every dot w ≠ v with a leaf has one
  that does. Leaves on one dot are images of each other, so par-universal ⇒ universal. The reverse fails.

"Peels alone" is used in two senses: in the lemma of §4 the rest is graceful; in §1 it is buildable. `sib.cpp` tests the first only. §3 below says which is needed where.

## 1. Universal implies LAST(2)

**Restated.** *If every (T, v) with at least two spares has a universal line, then for every T, v and leaf y ≠ v with at least two spares other than y, some class-A chain ends with
a move that adds y, v being on slot 0.*

* *y not a spare.* Some image σ(y) peels last from L, σ a symmetry fixing v. Naming the dot on each slot by σ⁻¹ gives the same line with y in that place and v still on slot 0. Step holds.
* *y a spare.* T − y still has two spares, so by the hypothesis **for T − y** it has a buildable line; y goes in at the far end (no bracket over the gap, distance m: sorted). Step holds.
* *The word "true".* It is needed: if L − z were graceful and L − y not, taking {y, z} off would show z, not y, as last. The definition has it.
* *Every tree with two leaves on one dot is graceful.* Root there. A star is graceful; otherwise a non-spare leaf exists. Holds.

**NO GAP FOUND.** Two wording points.

1. For a spare y the argument uses the hypothesis on the smaller tree, not the universal line of T. "Build T − y" should say so.
2. The headline "one single line of T … lets *every* leaf be the last one added, up to symmetry" leaves out that spares are excluded. The exclusion is needed: at 13 dots two trees, one of them
   `(()()((((((())(()())))))))`, have no universal line from which a spare peels last as well. No such tree has 12 dots or fewer.

**Tested** (own code): for every rooted tree with j ≥ 2 spares on 4 to 13 dots (1842 trees at 13), a universal class-A line exists, and LAST holds for every non-spare leaf. **Observation**, n ≤ 13;
this confirms the write-up to 13, not its 15. The class matters:

| no universal line, j ≥ 2 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| T | 0 | 2 | 10 | 41 | 139 | 426 | 1254 |
| N | 0 | 1 | 2 | 6 | 8 | 17 | 52 |
| B | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| A | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## 2. The lines for F(2; 1, b)

**What is argued.** Gracefulness, that x peels alone, and that one pair of B-leaves peels, "peels" meaning the rest is graceful. **What is only checked.** That the rest is buildable, b ≤ 30.

*Checked step by step.* For b even the B-leaves are on 1, 3..2h−5 without h, and 2h−3. That is 2h−6 = b of them. Step 1's list is 1..2h once each. Step 2 needs 2h−4 > h, so h ≥ 5. Step 3 needs h+1 ≤ 2h−5, so h ≥ 6:
at h = 5 slot h+1 is a spare, which is why b = 4 is left out. The new lengths are as printed (for h = 6 the run h−4..3 is empty). For b odd the B-leaves are on 2..2h−5 without h−1, which is 2h−7 = b. The pair 2, h
needs h ≤ 2h−5, so h ≥ 5, and the list is 1..2h−3 once each.
The write-up does not say that the pair is a true one; it is: the bracket A–x passes over the first leaf and is shorter, and does not pass over the second and is longer.
Non-spare leaves form two orbits, {x} and the B-leaves, so nothing else has to peel. **NO GAP FOUND** in the peels.

**The gap.** Finding 3 is worded with care ("every kind of leaf peels"). The closing line of §3, "This is the first infinite family with universal lines", is not: universal needs the rest to be
buildable, and that is checked for 27 values.

**The repair: buildable for every b.** Let K_h be L with x taken off.

* b even: K_h has 2h dots, v 0, c 2h−1, B 2h−3, A 2, spares 2h−2 and 2h−5, B's leaves on 1, 3..2h−6 and 2h−4.
* b odd: K_h has 2h−1 dots, v 0, c 2h−3, B 2h−4, A 1, spares 2h−2 and 2h−5, B's leaves on 2..2h−6.

1. *K_h is buildable.* Take the B-leaf on s, with 3 ≤ s ≤ 2h−6 (even) or 2 ≤ s ≤ 2h−6 (odd). The longer brackets are v's three, A–c, and the B-leaves on smaller slots; all pass over s. The shorter ones are B–c and the
   B-leaves on larger slots; none does. So it peels alone. By step 2 of the sibling lemma the others still peel alone afterwards, so all of them come off one by one, in any order.
2. What is left does not depend on h. Even: `0-7 0-6 2-7 0-3 1-5 5-7 4-5` on 8 dots. Odd: `0-5 0-4 1-4 0-2 3-4` on 6 dots. Both are buildable: the even one by taking off 3, then the pair 1, 2, then the pair 1, 3, then 1; the odd one by 2, 1, 1, 1 (slots renumbered each time).
3. *L is buildable*: K_h plus x, which is a single insert. So x peels last.
4. *L minus the pair is buildable.* Call it J. In J the dot x is on h−1 (even) or h−2 (odd) with a bracket of length h−3. The longer ones are v's three, A–c and the B-leaves to its left, and all pass over it; the shorter
   ones are B–c and the B-leaves to its right, and none does. So x peels alone, and J − x is exactly K_{h−1}, buildable by 1 and 2. ∎

So F(2; 1, b) has an explicit universal line for b = 3 and every b ≥ 5; b = 1, 2, 4 (8, 9, 11 dots) have one by the enumeration of §1 here. [`famB.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_sibB/famB.py)
checks every sentence of the write-up's argument and of the repair for b = 3, 5 and 6 to 200, B-leaves in random order: 0 bad.

**"First" is false.** v with two spares and one other child c with b leaves has one: v 0, c b+1, c's leaves on 1..b, spares b+2 and b+3. The leaf on 1 has length b, the three longer brackets are v's and pass over it, and
the rest is the same line for b−1. The sibling lemma too turns any line on which every leaf-carrying dot has a leaf that peels alone into an infinite family. What is new here is a family on the *tight* trees.

I did not check the count "only four lines for b = 6 to 14".

## 3. The sibling lemma

**Restated.** *L is graceful, y a leaf on w, L − y graceful, L⁺ = L with a leaf y₂ of w in the gap next to y on the side away from w. Then (i) L⁺ is graceful, and L⁺ − y and L⁺ − y₂ are both L; (ii) for a leaf l ≠ y, if L − l is graceful so is
L⁺ − l; (iii) for leaves p, q ≠ y with L − p − q graceful, L⁺ − p − q is graceful iff L − p − q − y is.*

* *Step 1.* y peels alone, so before it went in its gap was a port, and the port lemma gives the gap beyond y. Holds.
* *Step 2.* Taking l off is an insert read backwards, so the other brackets keep their order of length. A bracket passes over y before closing the slot iff it does after. T1 transfers both ways. Holds.
* *Step 3.* The two orders give the same line. Holds, also when l sits right beside y (y₂ goes between them).
* *Step 4, both directions.* No bracket ends between y and the gap beyond it, so the gap's shadow is the set of brackets over y; let there be c. The leaf would have length d + 1 in a line of m + 1 dots, so the gap is a port iff those are the c longest and
  d + 1 = m − c, which is T1 for y. Holds.
* *v stays on slot 0*: y is on slot ≥ 1, so the new dot is on slot ≥ 1. Holds. w = v is allowed.
* *Degenerate case.* If L is a single edge, w is itself a leaf until y₂ goes in. Harmless once "leaf" excludes v.

**Used silently.** (iii) says the rest is graceful, but a move needs {p, q} to be *true* in L⁺ as well. It is: if L⁺ − p were graceful, step 2 applied to L⁺ (y₂ and p both peel alone) would make L⁺ − p − y₂ = L − p graceful. One line should be added.

**Graceful or buildable?** For y the weak sense is enough: L⁺ is L plus a single insert, and both L⁺ − y₂ and L⁺ − y are L itself, so only L has to be buildable. For the *other* leaves the strong sense is needed and carries over: if L − l is buildable then L⁺ − l is L − l plus a
single insert at a port; the same for L − p − q under the condition. Single inserts are legal in T, N, B and A, so this holds in every class.

**Class of the pair.** In A nothing more is needed. In N the pair can stop being a near-miss: L = `0-1 2-4 0-3 0-4`, pair on slots 1 and 3, y on slot 2; the condition holds, but in L⁺ the pair is no longer an N-move (12,620 cases at 12 dots). So the pair half must not be quoted for class N.
In B no pair left the class in 636,388 surviving pairs, n ≤ 12 (**Observation**).

**NO GAP FOUND** for the lemma as stated (graceful sense) and for buildable lines in class A.

**(3′) Does universality carry over? FALSE as it stands.** Finding 6 says that a leaf peeling alone from a universal line can be doubled "under a stated condition" and that "this gives a universal line". The only condition stated is the one on pairs, and it is not enough:

* L = `0-1 1-3 2-5 0-4 0-5 0-6`, v with two spares and two legs v–1–3 and v–5–2. The leaf on 3 peels alone, the one on 2 is its mirror image, so L is universal. No pair without the leaf on 3 peels, so the condition is empty.
* L⁺ = `0-1 1-3 1-4 2-6 0-5 0-6 0-7`. The two legs are no longer alike, and the leaf on 2 peels neither alone (the shorter 1–3 and 1–4 pass over it) nor in a true pair. L⁺ is not universal.

With j ≥ 2 spares there is no example on fewer dots; with one spare the same line without its last spare, `0-1 1-3 2-5 0-4 0-5` on 6 dots, fails in the same way. The cause is that a symmetry of T that moves w is not a symmetry of T + y₂. It is not rare: at 12 dots 1,182 of the 21,601 steps from universal lines that meet the pair condition fail.

*Repair (class A).* Say that a leaf l is **kept** if L − l is buildable, or L − l − z is buildable for a true pair {l, z} with y peeling alone from L − l − z.

* **Par form.** *If L is buildable and every dot u ≠ v, w that carries a leaf has a kept leaf, then L⁺ is par-universal*, hence universal. (w is served by y₂.)
* **Orbit form.** *It is enough that every orbit, under the symmetries of T that fix both v and w, of non-spare leaves not on w has a kept member.* Each such symmetry extends to T + y₂ by fixing y₂, so the kept members serve their orbits in L⁺ too. ∎

Tested on all universal class-A lines with j ≥ 2 and every y, 3 to 12 dots: the orbit form held at 20,914 steps at 12 dots, 0 failures at any size. It is not necessary: 20,918 steps kept universality.

**The write-up's numbers.** `sib.cpp` tests par-universal lines, so its "0 violations" is right but does not test the sentence in finding 6. It also asks only for graceful rests, which is weaker than §1's definition. Both versions, 4 to 12 dots:

| | steps | kept | (T, w), j = 2, 12 dots |
|---|---|---|---|
| graceful rests, as in `sib.cpp` | 130,474 | 126,335 | 1,083 of 1,135 |
| buildable rests, as in §1 | 129,744 | 125,997 | 1,083 of 1,135 |

So the 95 % stands under the true definition. The lemma itself was tested on *all* graceful lines on 3 to 12 dots, not only the good ones: 1,053,963 steps, 676,326 pairs, 0 violations in (i), (ii), (iii), the true-pair line, and buildability in each class. The converse of (ii) also held throughout,
and follows from step 2 applied to L⁺.

## 4. Two legs of length 2 at v

**Restated.** *T is v with legs v–u₁–y₁ and v–u₂–y₂ and s ≥ 0 spares. On no graceful line with v on slot 0 are both L − y₁ and L − y₂ graceful.*

1. The dots other than v fill 1..n−1; those hanging on v give their own slot as length. So the two tips' slots and the two tips' lengths are the same two numbers. Holds. e₁ < e₂ is only naming.
2. T1 at each tip. Holds.
3. y₂ > u₂: the bracket covers y₁, so u₂ < y₁ < y₂, and e₂ = y₂ − u₂ < y₂ because u₂ ≥ 1. Holds.
4. y₂ < u₂: y₂ < y₁ < u₂; the other matching gives e₁ > e₂. So e₁ = y₂, e₂ = y₁, u₂ = y₁ + y₂. Holds.
5. u₁ > y₁ would put u₁ on u₂. So u₁ = y₁ − y₂. Holds.
6. A spare or u₁ on a slot s with y₂ < s < y₁ has a bracket longer than e₁ = y₂ that stops short of y₁, against T1. u₂ is beyond y₁. So the slots between are empty, y₁ = y₂ + 1, u₁ = 1. Holds. (The first sentence, that v–u₂ passes over y₁, is true and not used.)
7. y₂ ≥ 2: the bracket 1–(y₂ + 1) passes over y₂ and is shorter. y₂ = 1 is u₁'s slot. Holds. ∎

**NO GAP FOUND**, for every s. Tested with a separate script for s = 0 to 12 (5 to 17 dots), every graceful line: 0 with both tips alone.

**(4′) The sentence after it is FALSE.** "It is why two-leaf moves cannot be avoided in any universal line." The two tips are images of each other, so a universal line needs only *one* of them to peel, and lines with exactly one tip alone exist for every s from 1 to 12.
`0-1 1-3 2-5 0-4 0-5` (one spare, 6 dots) and `0-1 1-3 2-5 0-4 0-5 0-6` (two spares, 7 dots) are universal with single peels only. In class T, with no two-leaf move anywhere in the chain, every tree with j ≥ 2 on at most 7 dots has a universal line. True and enough for the
purpose: *a par-universal line of this tree needs a two-leaf move, whatever the number of spares.* The heading, and "SU impossible" (SU asks for every leaf, not every orbit), are correct.

## 5. Suggested edits

* §1: "for y a spare, use the hypothesis for T − y". Finding 1: "every leaf other than the spares".
* §3: replace the last paragraph by the argument in §2 here; drop "first".
* §4: add the true-pair line; state the carry-over in par or orbit form; say the pair half is for class A.
* Finding 6: "from a par-universal line", and give the condition. End of §4: "in any par-universal line of such a tree".

## 6. Running it

```sh
cd tools/meet/referee/work_sibB
g++ -O2 -o /tmp/sibB sibB.cpp && /tmp/sibB 13     # items 1, 3 and the class tables (63 s; 11: 1 s)
python3 legsB.py 12; python3 famB.py 200          # item 4; item 2 and its repair
```

`sibB.cpp` lists all graceful lines bracket by bracket (8,733,628 on 13 dots) and finds the buildable ones by peeling, where `src/laststep` grows them by moves. That makes the agreement of the counts above a real check.
