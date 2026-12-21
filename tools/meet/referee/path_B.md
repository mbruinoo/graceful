# Referee path_B: the path law, buried stays buried, the depth bound, the pathwidth argument; throat repairs; two stars

**Result.** All four arguments hold for all sizes; I found no counterexample and no missing step in the mathematics. Refereeing the pathwidth argument turned up two things that change the write-up:

* **The bound is sharper than written:** a chain with at most w waiting dots forces pathwidth ≤ **w**, not w + 1.
* **W, the write-up's surviving rule, is false.** "Some class A chain never has more than pathwidth + 1 dots waiting" **Fails** on a tree with 70 dots and pathwidth 3, on which *every* chain, in every class, has 5 dots waiting at some moment.
  Only counting is needed: the placed dots are always one connected piece, and pathwidth does not know that. An exact formula for the true least number replaces it (§5).

| # | Claim | Where | Verdict |
|---|---|---|---|
| 1 | Special places feed a path for ever | [PATHLAW](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/PATHLAW.md), "For ever" | **NO GAP FOUND** |
| 2 | Elsewhere at most 2 dots, steps 1 to 3 | PATHLAW, "Never more than 2" | **NO GAP FOUND**. "The brackets form a tree" must be stated: without it the law is **FALSE** at 4 dots |
| 3 | If only one bare path of 3 or more dots is missing: live iff it hangs at a special place, in every class | PATHLAW, "Why it matters" | **NO GAP FOUND** |
| 4 | Corollary 1, handle certificate | PATHLAW | **NO GAP FOUND** |
| 5 | Corollary 2, legs must be braided | PATHLAW | **NO GAP FOUND** |
| 6 | Inheritance: buried stays buried, items 1 to 4, all classes | PATHLAW | **NO GAP FOUND** |
| 7 | Depth bound, 4h ≤ 3r + 2, and 3h ≤ 2r + 2 in class T | PATHLAW | **NO GAP FOUND** |
| 8 | The picture of a build (the spine) | PATHLAW, last paragraph | **GAP REPAIRED**: two sentences say slightly too much |
| 9 | Every fixed bound on waiting dots fails, in every class | [WRITEUP](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/WRITEUP.md) §3 | **NO GAP FOUND**, and sharpened |
| 10 | W is "within 2 of the least possible" | WRITEUP §3, last paragraph | **FALSE**. The distance has no bound in one direction, and W itself fails at 70 dots |
| J2 | Repairs in [`throat_A`](throat_A.md) and [`throat_B`](throat_B.md): pairs step, buildable form, par condition | Job 2 below | all **NO GAP FOUND**; the two par conditions are **the same statement** |
| J3a | Two-stars lemma | [pieces](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pieces/WRITEUP.md) §4; Job 3, §9 below | **NO GAP FOUND**. "v on slot 0" is needed: with v inside it is **FALSE** at 5 dots |
| J3b | Its sharpness remark, "with five stars of one leaf it fails at 11 dots" | pieces §4 | The line is right, the count is **FALSE**: it has **four** stars and two spares. Three stars fail at 12 dots |
| J3c | One-dot reduction: an f-good line lets f carry any number of leaves | pieces §5 | **NO GAP FOUND**, with "peels" in (b) read as "the rest is buildable" and one line to cite |
| J3d | "The reduction fails for every M" | pieces §5 | **NO GAP FOUND** |

I did not read `path_A.md`. My programs are in [`work_path_B/`](work_path_B/) and were written from the statements alone.

## 1. The path law (claims 1, 2)

**Restated.** *L is a tree on m ≥ 2 dots with brackets of lengths 1..m − 1, each once. v is any dot. If v is an end, or if a common gap exists and v is on the length-1 bracket, a bare path of any length can be hung on v by sorted-gap inserts. Otherwise no
sequence of such inserts places 3 dots of a bare path.* At a special place some choices may still get stuck; the claim is that some choice never does.

*At the special places.* Both halves check. In the second, the new gap lies under every old bracket, because each of them passes over the new dot, and under the new one.

*Elsewhere.* Each step, with the sentence I had to supply for myself:

* **(1)** The k₀ brackets over g pass strictly over c afterwards. Exact.
* **(2)** More than needed is true: d = 1 already means k₀ = m − 1, so g was a common gap with v beside it. So **d ≥ 2** always. If c is an end, the longest bracket is c's only one, so v is the other end, and it was an end before.
* **Step 1.** The case "h is not under c's bracket" covers h on either side. For h to the right of c, e takes slot h and c is on h − D; the first old dot beyond h is on slot h of L₁. To the left it is the mirror image. A bracket passing strictly over c and over h is at least
  D + 1 long. For k = 0: the longest bracket passes over every inner gap, so h is an end gap.
* **(3)** Over the gap just right of c lie the brackets that pass over c, and c's own. All have length ≥ d ≥ D. Correct.
* **(4)** Correct, and it gives D ≥ 2.
* **Step 3.** Step 1 is used for the triple (c, e, f) with L₁ as starting line. That is legal, since its only hypothesis is "c is not special in L₁". The four bullets cover all lengths: above D, equal to D, D′ to D − 1, below D′. A bracket over h′ but not over e cannot end *at*
  e, which has one bracket, so it ends in J′. The last line compares two lines: the bracket of length D − 1 is shorter than D, so it has the same length in L₁ and L₂, and (3) may be used for it.

**The hypothesis to state.** The section "Setting" asks only for one bracket of each length. Step 3 uses that the tree is connected, once. Without that the law is false: on 4 dots, brackets 0-3, 0-2, 2-3 with dot 1 bare, a path of at least 4 dots hangs on slot 2, which is not special.
The failures are common (9,564 dots on the non-tree lines with 9 dots), so connectedness is really what stops the path.

**Tested.** `pathB path M` tries every insert, and also checks (2), step 1, (3) and (4) one by one.

| dots | lines | buried dots with longest path 0 | 1 | 2 | 3 or more |
|---|---|---|---|---|---|
| 11 | 155,632 | 963,430 | 366,348 | 59,892 | 0 |
| 12 | 1,112,032 | 8,055,408 | 2,663,946 | 355,800 | 0 |
| 13 | 8,733,628 | 72,905,708 | 20,757,974 | 2,206,836 | 0 |

All sizes from 3 to 13: 0 exceptions, 0 failed steps. Special dots were tested to 6 more path dots, on the random lines to 12. The values 0, 1, 2 first occur at 4, 5 and 6 dots.
Random lines, made by random slides and random moves that favour buried dots: 28,087 lines, 4 to 200 dots, 899,090 buried dots, of which 116,970 take one or two path dots. 0 exceptions.

## 2. What follows at once (claims 3, 4, 5)

* *Claim 3.* Both leaves of a two-leaf move hang on old dots ([`end_A`](end_A.md) §1), and a missing bare path offers one place at a time. So only single inserts are left, in T, N, B and A alike. Correct.
* *Claim 4.* The first three moves are forced: c, then e, then f, each alone. Correct. "Exactly one dot waits, for exactly one child" is needed on the line *before* c.
* *Claim 5.* Correct for single inserts. A leg may still go on inside a two-leaf move, which places a dot elsewhere too; the text says the same ("a step elsewhere").

## 3. Inheritance (claim 6)

* *Item 1.* The new end hangs on the opposite end, by the bracket of length m − 1. That dot is old, and nothing was put beyond it. For pairs both new dots cannot be ends, since they would hang on each other.
* *Item 2.* Taking out a dot merges two gaps, and an old bracket over one of them is over the merged gap. It works for two leaves at once and never uses the halfway line, so it is the same in all classes.
* *Item 3.* Second case: v has the gap g′ and then its new leaf beside it. With the new leaves out, the merged gap is common and beside v. The old length-1 bracket lies over it, so it joins the two dots beside it, and v is one of them. Correct.
* *Item 4.* The parent is old and on the length-1 bracket, so item 3 applies. Correct.
* "Everything hung below a buried dot is buried": the first half keeps old dots buried, the second makes each new one buried. Correct. Two dots of the length-1 bracket and two ends give at most 4 special dots.

**Tested.** Every last move, single or two-leaf, onto every graceful line with 5 to 11 dots: 513,648 moves, 0 exceptions. Random lines: 1,906,911 single moves (to 200 dots) and 478,660 two-leaf moves (to 24 dots), 0 exceptions.

## 4. The depth bound and the picture (claims 7, 8)

The count is right. The path x₁…x_h starts at a child of the buried dot; by claim 6 every x is buried when it is placed; so three moves in a row that each place one x alone would hang three dots of a bare path on a buried dot. At most j = r − h moves
touch anything off the path, they make at most j + 1 groups, and each carries at most one x. *Live* may start at any graceful line, reachable or not.

**Tested** on every live sub-line of every graceful line with 5 to 11 dots, found by taking moves back: 4,050,772 rows, 0 exceptions. Deepest branch seen below a buried dot, with r dots missing (n ≤ 11):

| r | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| class A, seen / bound | 1 / 1 | 2 / 2 | 2 / 2 | 3 / 3 | 4 / 4 | 4 / 5 | 4 / 5 |
| class T, seen / bound | 1 / 1 | 2 / 2 | 2 / 2 | 3 / 3 | 3 / 4 | 3 / 4 | 3 / 5 |

So the bound is reached in class A for r ≤ 5. With one dot missing off the path, depth 5 (class A) and 4 (class T) were never seen. That is an **Observation** (n ≤ 11), and perhaps a small improvement to look for.

**The picture, repaired.** That the once-special dots form a subtree, and that each of its two parts is a caterpillar, is correct: at each part two joined dots are special, a new one hangs on one of them and replaces the other.

* "Only the spine can run on by itself" should be "only a dot that is special *now*". A spine dot can be buried later, and then the path law applies to it.
* "Paid for, dot by dot" is too strong. The bound gives h ≤ 3j + 2 (2j + 2 in class T): one dot elsewhere can pay for three on the leg.

## 5. Waiting dots (claims 9, 10)

**The written argument holds.** Placed dots always form a connected piece, so "waits" is the same as "has an unplaced neighbour". The count after a whole move is at most w, halfway at most w + 1. Vertex separation equals pathwidth (Kinnersley 1992, **Classical**, used as
quoted). The trees with 2, 7, 22, 67, 202 dots have pathwidth 1, 2, 3, 4, 5.

**Sharper: pathwidth ≤ w, for n ≥ 3.** *The two dots of a two-leaf move can be listed in an order that never exceeds the larger of the counts before and after the move.* Let a be the count before, and give a new dot +1 if it waits, and −1 if it lets its parent stop waiting.

1. *Different parents.* Each new dot changes the count by −1, 0 or 1. List the smaller change first. If it is ≤ 0, halfway is at most a. If both are 1, halfway is a + 1, below the count after.
2. *Same parent.* It can stop waiting only when both are placed. List a dot that does not wait first: halfway is a. If both wait, halfway is a + 1, and the count after is a + 2 or a + 1.
3. *Start edge.* After one dot the count is 1, and the start edge itself has at least one waiting dot when n ≥ 3. ∎

**The exact least number.** Hang the tree on a start dot. Give a leaf cost 0. Give any other dot **max(1, c₁, c₂ + 1)**, where c₁ ≥ c₂ are its two most expensive branches (c₂ + 1 left out when there is only one). Let cost(T) be the smallest value at the start dot, over all start dots.
*If gracefulness is ignored, cost(T) is the least possible largest number of waiting dots, with single or two-leaf moves alike (n ≥ 3). So every chain in every class has at least cost(T) dots waiting at some moment.*

1. By the lemma above only orders that add one dot at a time matter.
2. *Enough.* Place the dot, then its branches one after another, the most expensive last. The dot waits during all branches but the last.
3. *Needed.* c₁ is clear, and so is 1. For c₂ + 1 with c₂ ≥ 1, take the moments when each of the two branches has its own largest count. If they are the same moment, the count is at least 2c₂. If not, then at the earlier one the other branch is unfinished. So something
   outside the first branch waits: a dot in the other branch, or the dot above both. That is one more than c₂ at least. ∎

**The smallest trees.** A branch of cost k needs s = 2, 5, 11, 23, 47 dots for k = 1 to 5: two copies of the one before on a new dot. Three branches of cost k − 1 on a new dot give a tree C(k) of cost k: 7, 16, 34, 70 dots for k = 2 to 5.
*No smaller tree has cost k.* If some bracket of the tree has cost ≥ k on both sides, there are at least 2s(k) = 4s(k − 1) + 2 dots, which is more. If not, walk from any dot into a branch of cost ≥ k as long as there is one. The walk never turns back, so it stops at a dot with
no such branch, and there two branches cost exactly k − 1. Suppose there is no third. Step into one of the two. The branch looking back costs at most k − 1, so the new dot is again a dot of this kind, and it needs a second branch of cost k − 1, straight on. If that is always there the
walk never ends. If it is missing, that dot, used as start dot, costs less than k. Both are impossible, so there is a third branch. ∎

**W fails.** C(5) has 70 dots and cost 5. Its pathwidth is at most 3: a main path through a dot and two of its children lowers a branch of cost 3 or 4 to branches of pathwidth 1, so those have pathwidth ≤ 2, and the centre adds one. So pathwidth + 1 ≤ 4 < 5. The same count gives
pathwidth of C(k) ≤ ⌈(k − 1)/2⌉ + 1, so **"pathwidth + c" Fails for every fixed c**. This is why W passed: its tests stopped at 60 dots and Sep4, and by counting alone it cannot fail below 70: with pathwidth 2 the cost is at most 3 (start at an end of the main path; a caterpillar hung on it costs at most 2), and pathwidth 3 needs cost 5.
I did not search for a class A chain on C(5); W fails whether or not there is one.

**What to carry instead.** W′: *some class A chain never has more than cost(T) + 1 dots waiting.* Every tree with n ≤ 15 has cost = pathwidth: both are 1 exactly for caterpillars, cost 3 needs 16 dots, and pathwidth 3 needs 22. Always cost ≥ pathwidth.
So W′ inherits all the evidence for W, and is an **Observation** (n ≤ 15) on the write-up's own count. As a first look, the write-up's `chain.cpp` finds a chain for C(3) with 3 waiting and for C(4) with 5.

**Corrections to the table in §3.** "At most 3 wait" fails by counting alone at 34 dots, on C(4), not first at 67. "At most 4 wait" fails by counting at 70; the search result on Sep4 (67 dots, cost 4) is still the smaller one. "At most 2" fails by counting at 16, and by search at 11.

*Not new as a phenomenon.* That connected search of a tree can cost about twice the free search is, from memory, in Barrière, Flocchini, Fomin, Fraigniaud, Nisse, Santoro and Thilikos, *Connected graph searching* (2012). I have not opened it. **To be checked before the formula is called ours.**

**Tested.** `cost.py`: on 150 random trees with 3 to 12 dots the formula equals exhaustive search, with singles only and with two-leaf moves, and pathwidth never exceeds it; also exhaustive on C(3), 16 dots. An explicit order of C(5) with at most 3 listed dots waiting is built and counted;
the write-up's `pathwidth.py` says 3 as well.

## 6. Job 2: the repairs in the two throat reports

The lemma is in [`src/bareleaf/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bareleaf/WRITEUP.md) §2 and §3. Notation: L⁺ is L with a leaf y of w in the throat, w ≠ v.

| Repair | [throat_A](throat_A.md) | [throat_B](throat_B.md) |
|---|---|---|
| Pairs step: a leaf that did not peel alone never starts to | **NO GAP FOUND** (§1, "Converse") | **NO GAP FOUND** (§1, "The clause to add"; also a second, direct route in §2) |
| Buildable form, single peels | **NO GAP FOUND** (§1, "1b") | **NO GAP FOUND** (§1 and §2) |
| Buildable form, pairs stay in their class T, N, B, A | **NO GAP FOUND** (§2) | **NO GAP FOUND** (§2) |
| When a par-universal line stays par-universal | **NO GAP FOUND**: sufficient | **NO GAP FOUND**: necessary and sufficient |

* **Pairs step.** Both say the same: T1 for a leaf in L⁺ contains T1 for it in L, since an insert keeps the old brackets in order and on their side. w is in no true pair, because it peels alone when it is a leaf. So w is still there when p and q are out, and y fits into L − p − q. Complete.
* **Pairs keep their class.** On the halfway line L − p every bracket passes over the throat, so all lengths go up by one and one bracket of length 1 is added. So D, M become D + 1, M + 1, and the two new brackets go up by one as well. Complete, given the definition of N in
  [`end_A`](end_A.md) §1, which speaks of lengths only. It can be read backwards, because on the halfway line of L⁺ no bracket but y's has length 1.
* **Par condition.** A: *if w is a leaf on x ≠ v and x has other leaves, one of those others peels last.* B: *every dot u ≠ v that carries a leaf other than w has a leaf other than w that peels last.*
  **They are the same statement**, since both assume L par-universal. For u other than x the leaves of u do not include w, so B asks only what par-universal already gives. For u = x, B is A word for word. If w is not a leaf, or hangs on v, both ask nothing.
  They differ in what is claimed: A shows that it is enough and that it carries over to the next step; B shows that it is also necessary.
* **B's "necessary"** rests on one line in brackets: if L⁺ − l is buildable, so is L − l. I filled it in. Put K = L − l, which is graceful by the "iff" for single peels. Take the last move of a chain for K + y.
  If it is y alone, K is buildable. If it is another single leaf l′, then l′ ≠ w, K − l′ is graceful and has the throat, and induction on size applies. If it is a true pair, y is not in it, and it is a true pair of K of the same kind. A pair that is not true splits into two singles. ∎
  The case of split pairs is not mentioned there; it is harmless.

**Tested** (`throatP N`, my own code, L⁺ with 3 to 13 dots, every graceful line): 60,347 steps, 289,407 single leaves, 55,172 true pairs; 0 violations of the "iff" for peels, pairs, pair class, or buildable rests, in any of the four classes. Class A: 24,465 steps from par-universal lines, 480 lose it,
and each referee's condition decides every one; the two conditions never differ, in any class. The counts agree with both reports: their 60,358 steps include the 11 with w = v on a star, and B's 24,464 leaves out the start edge.

With these, the pairs step, the buildable form and the par condition each have an author and a second reader.

## 7. Suggested edits

1. PATHLAW, "Setting": say that the brackets form a tree. Add the 4-dot example.
2. PATHLAW, last paragraph: the two sentences of §4 above.
3. WRITEUP §3: pathwidth ≤ w; replace the bound "within 2" by cost(T); correct the table.
4. WRITEUP headline 3 and §1, §6: W **Fails** at 70 dots, on C(5). Carry W′ instead.
5. The sharper bound, the cost formula and C(k) are mine and need a second reader.

## 8. Running it

```sh
cd tools/meet/referee/work_path_B
g++ -O2 -std=c++17 -o /tmp/pathB pathB.cpp; g++ -O2 -std=c++17 -o /tmp/throatP throatP.cpp
for m in 3 4 5 6 7 8 9 10 11 12 13; do /tmp/pathB path $m; done      # §1; 13 is the slow one
/tmp/pathB graph 9                                                    # not trees: the law fails, BAD lines expected
for n in 5 6 7 8 9 10 11; do /tmp/pathB moves $n; done                # §3, §4
/tmp/pathB big 60 1500 1; /tmp/pathB big 100 400 2; /tmp/pathB big 200 60 3
python3 cost.py trees; python3 cost.py brute 150                      # §5; the last line of `trees` lists C(5)
for n in 3 4 5 6 7 8 9 10 11 12 13; do /tmp/throatP $n; done          # §6; 3 s
```

## 9. Job 3: two stars on v, and any number of leaves on one dot

Both arguments are in [`src/pieces/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pieces/WRITEUP.md), §4 and §5. Both hold for all sizes.

### 9.1 The two-stars lemma: NO GAP FOUND

**Restated.** *v is on slot 0 and carries u₁ with a ≥ 1 leaves, u₂ with b ≥ 1 leaves, any number of spares, and nothing else. No graceful line lets a leaf y₁ of u₁ and a leaf y₂ of u₂ both peel alone.* Peeling alone asks only for a graceful rest, so the lemma also covers buildable rests.

* **1.** Slots 1..N hold neighbours of v (set X) and star leaves (Z). Bracket v–x has length x, so the lengths left for the star brackets are exactly Z. Correct.
* **2.** T1 read twice. Correct.
* **3.** Every dot right of y₂ is a leaf, on v or on a star centre, so it is the right end of one bracket. The count N − y₂ is right, and u₂ ≥ 1 gives the contradiction.
* **4.** y₂ lies outside y₁'s bracket and left of y₁, so y₂ < u₁. Then v–u₁ has length u₁, passes over y₂ and not over y₁. T1 twice gives e₂ < u₁ < e₁. Correct.
* **5.** For a neighbour x of v, "over yᵢ" is x > yᵢ and "longer than eᵢ" is x > eᵢ. Both ends of the interval are in Z, the end eᵢ by step 1. Correct, also if eᵢ < yᵢ.
* **6.** A star leaf right of yᵢ has its centre right of yᵢ too, because both centres are right of both leaves (steps 4 and 5). Correct.
* **7.** Works in both directions: eᵢ has rank rᵢ + (eᵢ − yᵢ), and this is z − 1 − rᵢ.
* **8.** Both intervals are centred at the same rank, so one contains the other. In a run of consecutive slots mirror ranks have equal sums, so u₁ = u₂. If yᵢ = eᵢ the interval is the middle dot and the sum is still right. ∎

**v must be on slot 0.** The setting says so, the headline does not. Smallest failure with v inside, 5 dots: brackets 0-4 0-3 1-3 1-2, v on slot 3. The leaves on 4 (star centre 0) and 2 (star centre 1) both peel alone. This is the bare path on 5 dots.

**How sharp it is.** The line quoted in the write-up is the only one on 11 dots, for any number of stars, and it is buildable. But its stars are 1–8, 5–7, 6–3 and 10–2, and 4 and 9 are spares. So "five stars" should be **four**.
On 12 dots **three** stars are enough: 0-11 0-10 2-11 1-9 0-7 0-6 0-5 0-4 3-6 6-8 0-1, buildable, with star centres 1, 6, 11. So two is the largest number of stars for which the lemma is true.

**Tested** (`starsP`, leaves really taken out and lengths measured): all 80,796 lines on 5 to 18 dots, and all 56,315 lines with at most 4 star leaves on 24, 30 and 32 dots: none with one leaf of each star.
A second program, starting from all graceful tree lines, agrees to 12 dots. The write-up's 13,527 lines to 15 dots are my 13,531 without the 4 lines on 5 and 6 dots.

### 9.2 The one-dot reduction: NO GAP FOUND

**Restated.** *L is a line of (T, v), f ≠ v carries a leaf. (a) A leaf y of f peels alone and the rest is buildable. (b) For every other dot g ≠ v with a leaf, some symmetry of (T, v) that fixes f takes g to a dot with a leaf that peels last, alone, or in a true pair {p, q} without y such that y still peels alone from
L − p − q. "Last" means the rest is buildable. Then T with any further leaves on f and any further spares has a universal line.* The write-up says "peels" in (b); without a buildable rest the result would be graceful but not universal.

* **Step 1.** The sibling lemma (README §28, **Proved**). The rests stay buildable, since L⁺ − l is L − l with one single insert, y′.
* **Step 2.** L⁺ − p − q is L − p − q with y′ beside y, which is legal exactly because y peels alone there. Two things to add. The pair is still a *true* pair, because a leaf that did not peel alone never starts to ([throat_A](throat_A.md) §1, checked in §6 above).
  And f is never in the pair, because it carries y. Then y peels alone from L⁺ − p − q by the same lemma, so (b) holds again. Correct.
* **Step 3.** Extend the symmetry by fixing the new leaf. Correct.
* **Step 4.** The far-end spare adds one longest bracket over every gap. T1 is unchanged for every other leaf, before and after any peel. Correct.
* **Universal at the end.** A leaf on f is moved to y by a swap. A leaf on g is moved to the leaf that peels by the symmetry and a swap. Correct. ∎

The pair condition was an **Observation** with one reader in README §28. It enters here only in the direction "y peels alone after the pair, so the pair survives", which is the proved pair clause of the sibling lemma. So the reduction does not rest on that Observation.

**"Fails for every M".** A v with two stars of M leaves each needs, at both centres, a leaf that peels alone from one line. The two-stars lemma forbids it. Correct for every M ≥ 1, any number of spares.

**Tested** (`goodP N 1`): every graceful line on 4 to 10 dots, every f and y: 9,155 f-good cases, each enlarged by 0 to 3 twins and 0 to 2 spares. 100,705 larger lines, all f-good again and all universal, class A.
The counts for two spares at 12 dots come out as in the write-up's table: 713 of 737, 255 of 259, 87 of 90, 32 of 32. I did not check the 13-dot column or the core table.

### 9.3 Suggested edits

1. §4: "four stars", not "five"; add the 12-dot line with three stars. Say "v on slot 0" in headline 3, with the 5-dot example.
2. §5: "peels, the rest buildable" in (b); cite the converse line in step 2; drop the remark that (b) leans on an Observation.
3. README §28, "Two short legs", is now the case a = b = 1.

```sh
g++ -O2 -std=c++17 -o /tmp/starsP starsP.cpp; g++ -O2 -std=c++17 -o /tmp/goodP goodP.cpp      # in work_path_B; about a minute in all
for n in 5 6 7 8 9 10 11 12 13 14 15 16 17 18; do /tmp/starsP $n 99; done; for n in 24 30 32; do /tmp/starsP $n 4; done
for n in 5 6 7 8 9 10 11 12; do /tmp/goodP $n 0; done; for n in 4 5 6 7 8 9 10; do /tmp/goodP $n 1; done; /tmp/goodP 12 2
```
