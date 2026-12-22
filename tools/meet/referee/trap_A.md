# Referee A: the zigzag trap (`src/pdtower` §4)

**Result.** The trap is real, for every size. A leaf-or-pair tower on a path that leaves the zigzag at r ≥ 11 nodes adds at most 6 more nodes. I found no case lost in `symb.cpp`, and I get the same bound by a different and simpler route: a closed formula for the lengths the zigzag leaves free, which turns every step into linear equations with a nonzero determinant.
My families and a plain search give **the same set of lines at every r from 11 to 260**. The conclusion holds for *classes of lines*. The sentence "no property of (T, v)" is wider than what is argued, and I reword it.

Item refereed: [`src/pdtower/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdtower/WRITEUP.md) §4. I did not read `trap_B.md`.

| # | claim | verdict |
|---|---|---|
| a | An open line cannot be reached from one that is not open | **NO GAP FOUND** (one idle remark; it holds for more than is claimed) |
| b | The open lines of a path are Z and Y, one each per size; K per size for a spider with v in the centre | **NO GAP FOUND** (for K legs: at n ≥ K + 1 nodes) |
| c | One leg gets at most 4Δb + 3 nodes | paths: **NO GAP FOUND**. Three or more legs: **GAP REPAIRED**, a leg that starts from nothing needs + 4; no later number changes |
| d | r ≥ 11: at most 6 more nodes | **NO GAP FOUND** in `symb.cpp`; **re-derived** by my own method for all r |
| e | Paths with b ≥ 8, a ≥ 4b + 13 have no tower | **NO GAP FOUND** |
| f | Finitely many base cases do not help | **NO GAP FOUND** for classes of lines |
| g | "No property of (T, largest-degree v) can be carried …" | **GAP REPAIRED**: as worded it is too wide; exact statement in §6 |
| h | v with legs a, 7, 1: no tower for a ≥ 94 (and a, 8, 1 for a ≥ 98) | **NO GAP FOUND**; the case list re-derived for all r ≥ 60 |

(d), (e), (f), (h) are computer-assisted: the case list is finite and covers all r, but a person has not read it case by case.

**Conventions.** v is on slot 0. A step adds one leaf, or two leaves that do not hang on each other. Allowing every such pair, not only true pairs, is the safe side: it can only make more towers. R = nodes of the bare zigzag, so r = R for Z and r = R + 1 for Y.

## 1. Step (a)

Restated: *let L be a graceful line of a spider with v in the centre, on slot 0, not open. No step gives an open line.*

* *1.* If L⁺ has a gap under every bracket, the old gap g that contains it lies under every old bracket. So the length-1 bracket u–w lies across g. If u = v, every bracket starts at v, L is a star and w is a leaf: open. So u, w ≠ v and neither is a leaf. ✓
* *2.* Nothing goes into g: u–w keeps length 1 and is still *the* length-1 bracket; neither end becomes a leaf. ✓
* *3.* Something goes into g: every old bracket passes over g, so all old lengths are now at least 2 and the length-1 bracket is new. It must pass over the common gap, which lies between u and w. So its two ends are neighbours among u, the new nodes in g, and w. One end is new, and it hangs on u, on w or on another new node, none of which is allowed. ✓

"v beside g happens only to 3 nodes" is not needed: v beside g means a star, which is open. The argument never uses that at most two nodes are added. **It holds for steps of any number of leaves**, as long as new nodes do not hang on each other.

## 2. Step (b)

* *1.* A length-2 bracket passes over two gaps. One is g, whose ends are u and t, so the bracket ends at u or t. Not t, a leaf. ✓ (3 or more nodes.)
* *2.* Every other bracket passes over g and does not end on t, so it passes over t. All lengths drop by one and the merged gap is still under everything. For u ≠ v, u has exactly two brackets, so it becomes a leaf on the length-1 bracket. ✓
* *3.* It ends at u = v: a star with d leaves, 1 ≤ d ≤ K. Backwards there is no choice, because the length-1 bracket of the star is v–(slot 1), and later its only leaf is the last node put in. So there is one line for each d and each size. ✓ d = 1 is Z, d = 2 is Y; in general d − 1 single leaves end on the last slots.

## 3. Step (c)

A tip c of a non-open line is special for the [path law](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (§29) only if it is on the last slot. The other special case, a common gap with c on the length-1 bracket, is "open". A single leaf is a sorted-gap insert (T2), so the law applies. From an inside tip: at most 2.
From the last slot: a new end node would have to hang on slot 0, so the next node goes inside. The line is still not open by (a), so 2 more: 3 in all. Every other step gives this leg at most one node and some other leg at least one. Sum: 3 + Δb(1 + 3). ✓

**Repair.** This counts a leg that already exists. A leg that starts from v outside open lines can take 1 + 3, so the bound is then 4Δb + 4 *in total*.

* On paths this never happens. A path line with v at the end is forced (0–(n−1), then (n−1)–1, …), so it is Z. A non-open path line already has two legs.
* With three legs, 4Δb + 4 is below 58 + 4Δb + 3, so the numbers 93 and 97 stand.
* In (f), read for spiders, write q + 4b + 4.

## 4. Step (d): is the case analysis of `symb.cpp` complete?

**Yes, as far as I can find.** What it does, and where a case could have been lost:

| question | answer |
|---|---|
| What is a symbolic state? | A residue class and range of r, and for each added node its gap, as ak + b with r = Mk + i. All other data follow from these |
| Why finitely many? | A step has a list of candidates whose length depends only on the number of added nodes. Splits happen only at a sign change or a division. Depth ends at 6 |
| One leaf, length l | New lengths miss l, so the old bracket l (if any) passes over the gap and l − 1 (if any) does not. If one is absent, l is 1 or m; if one is an added bracket b, l is b or b + 1: the list `kn` ✓ |
| Both are zigzag brackets | Zigzag brackets are nested and stay in length order, so they started as D − 1, D. Left end: 2g = R + 1 − l + c + 2b with 0 ≤ b, c ≤ A, range 1 … 3A + 1 ✓. Right end: 2g = R + l − c + 2b, range −A … 2A ✓ |
| The leaf of Y is not counted in A | Safe: no zigzag bracket passes over it, and it is not in front of any gap inside the zigzag ✓ |
| Two leaves, L₁ < L₂ | Old L₁ − 1 is passed over by neither and old L₁ by at least one, so one of the two gaps switches there. Old L₂ − 1 is passed over by both and old L₂ − 2 not by both, so one gap switches there ✓. This holds also for L₂ = L₁ + 1, L₁ = 1 and L₂ = m + 1 (values 1 and m are in `kn`) ✓ |
| Order and shift of the pair | All of: which tip gets the front node, left or right, parent shifted by 0, 1 or 2 ✓ |
| Tests that drop a candidate | Each asks for something true of every graceful line: T1 on added brackets and on some zigzag brackets, no equal lengths. The duplicate test is off near the centre, where one bracket is met from both sides ✓ |
| Lines dropped as "zigzag again" | Only at the first step, only for a tip leaf of length 1 and v-leaves past slot R. With length 1 every old bracket passes over the gap, so it is open ✓ |
| Splitting | `sg` covers negative, zero, positive and the infinite end; `half` splits by parity; `solve` runs through all residues ✓ |

Two notes. The program has no overflow guard; my run of the same problem traps at 10¹⁷ and was not triggered. It keeps 2 lines too many at r = 15 and 16, as the write-up says; mine keeps none.

## 5. Step (d), my own argument for all r

**Entry lemma.** *Put A new nodes into gaps g₁, …, g_A of the bare zigzag with R nodes (gap g is in front of old slot g, 1 ≤ g ≤ R). Let E(g) = R − 2g + 1 if 2g ≤ R ("left"), and 2g − R otherwise ("right"). Sort: E₁ ≤ … ≤ E_A. Then the zigzag brackets have distinct lengths, and the lengths from 1 to R + A − 1 that they miss are exactly E_i + i − 1, i = 1..A.*

*Argument.* The zigzag bracket of length D sits on slots ⌊(R−D)/2⌋ and ⌊(R+D)/2⌋, so the brackets are nested. It passes over gap g iff ⌊(R−D)/2⌋ < g ≤ ⌊(R+D)/2⌋. This means D ≥ R − 2g + 1 and D ≥ 2g − R, that is, D ≥ E(g).
So its new length is D + #{i : E_i ≤ D}, which increases strictly with D. If D < E_i the new length is at most E_i + i − 2; if D ≥ E_i it is at least E_i + i. So E_i + i − 1 is missed. These A values are distinct, and exactly A values are missed. ∎

**So the line is graceful iff the added brackets have exactly the lengths E_i + i − 1.** No condition on the zigzag is left to test, near the gaps or anywhere else.

```
 one new leaf x on the zigzag tip or on an added tip, left end of the zigzag

     E(x) = R - 2g + 1        what x takes away from the zigzag
     length of x = +-g + c    what x brings
     they must fit together:  +-g + c  =  (some E_i) + i - 1
```

**Finitely many candidates, whatever R is.** Fix the *type* of a step: the parents; left or right; the place of each new node in the row of added nodes and in the order of E; and the index i whose value E_i + i − 1 is its length. By induction all earlier gaps are affine in R, for each parity of R. The unknown gaps then satisfy linear equations:

* One leaf. Its length has coefficient ±1 in g. The value it equals is known (coefficient 0) or its own (∓2 or ±2). Coefficient in total: ±1 or ±3.
* Two leaves. The rows are (±1 or ±3, 0) if a node takes a known value or its own, and (±1, ±2) if it takes the other's. Both own or known: determinant ±1, ±3, ±9. One crossed: that value is used up, so the other node takes a known one; the matrix is triangular with ±1, ±1. Both crossed: ±1 ± 4 = ±3 or ±5. **Never 0.**

So each type gives one candidate, affine in R. Every remaining condition is an equation, an inequality or a divisibility in R, and cuts the set of R down to an interval and a residue class. Nothing is estimated and nothing is split. The number of types depends only on the number of added nodes. If no line with 7 or more added nodes survives, the bound holds for every R. ∎ (given the run)

**The run.** [`allr.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_trap_A/allr.cpp) goes through all types; 3 s for r ≥ 11 with no upper end.

* **Most nodes added: 6.** 74 families; by nodes added 4, 20, 12, 20, 10, 8. No determinant 0, no overflow.
* Six nodes are reached for infinitely many r: four families, r ≡ 5 and 16 (mod 30), with r ≥ 35 and r ≥ 16, two for each class. The other four of the eight are single lines at r = 16. This is the write-up's pattern.

**Checks.** [`brute.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_trap_A/brute.cpp) uses no lemma: it puts leaves in and asks only that the new lengths are 1..M−1, each once.

| check | range | result |
|---|---|---|
| Lines from the families = lines from plain search, as sets ([`cmp.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_trap_A/cmp.py)) | every r = 11 to 260, 1,418 lines | equal at every r |
| The same with three legs, up to 5 nodes added | r = 20 to 60, 1,392 lines, 698 families | equal at every r |
| Plain search at larger r | 500, 777, 1000, 1001 | 1, 2, 5, 4 nodes added |
| Small r, the write-up's table | r = 5 to 10 | 6, 5, 3, 2, 2, 9: agrees |
| `leave.cpp` against `brute.cpp`, maxima and line counts | r = 11 to 60 | agree |
| `symb.cpp` run again | r ≥ 11 | none with 7, most 6 |
| Entry lemma alone ([`entry.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_trap_A/entry.py)) | 20,000 random insertions, R ≤ 60, up to 8 nodes | 0 exceptions |
| (a), (b) on *all* graceful lines, built or not | paths to 14 nodes, 3 legs to 13, 4 legs to 11 | open lines 2, 3, 4 per size, all zigzags; 0 steps from not open to open |
| (c), longest run on one leg outside open lines | same lines | at most 2 on every leg, new legs included; the bounds 3 and 4 were not reached |

**Can the code say yes?** Yes: legs (14, 8), (13, 6, 1) and (103, 6, 1) have a tower.

## 6. The conclusions

**(e) Paths.** In the open part one leg has at most one node. Left at r ≥ 11: that leg ends with at most 7. Never left: at most 1. Left at r ≤ 10: a ≤ 9 + 4b + 3. So b ≥ 8 and a ≥ 4b + 13 is impossible. ✓
*Direct search from the single edge, nothing assumed:* NO for b = 8 and every a = 45 to 110, and for legs (49, 9), (53, 10), (57, 11). At most 28 lines are alive at any one size.

**(h) Three legs.** Left at r ≥ 60, the zigzag leg has at least 57 edges, so it is the long one. My solver with the other legs held to (7, 1), then to (8, 1), ends with no line of that shape for any r ≥ 60. Left at r ≤ 59: a ≤ 58 + 4·8 + 3 = 93, and 97 for (8, 1). ✓
*Direct search:* NO for (93, 7, 1), (94, 7, 1), (95, 7, 1), (100, 7, 1), (98, 8, 1). *Control:* for (6, 1) my solver finds towers exactly at a ≡ 103, 158, 645 (mod 1458) and in two classes mod 7290, as the write-up says.
I did not check the rest of the share table, the spider bound 13 for r = 12 to 130, or the family with 15.

**(f) Finitely many base cases.** ✓ for lines. A line on legs (a, 8) steps down to a line L of a base tree with legs at most q. If L is not open, a ≤ q + 4b + 3 = q + 35. If L is a zigzag, (e) applies from L upwards. So a > q + 44 fails.
The argument also covers lines on the way down where v is an end of the path. The same words with legs (a, 7, 1) give it for v of degree 3.

**(g) The sentence in the headline.** "No property of (T, v)" is too wide. The property "T has a graceful line" of a path T does survive taking a leaf off, by choosing a *different* line for the smaller path. What is argued is about lines:

> **What holds.** Let C be any set of graceful lines with v on slot 0 such that every line of C, except those on finitely many trees, has a leaf or a true pair whose removal, *slots closed up and nothing else moved*, leaves a line of C. Then infinitely many pairs (T, v) with v of largest degree have no line in C: all paths with legs a, 8 and a large enough, and all spiders with v in the centre, legs a, 7, 1 and a large enough.

It follows that no induction whose step is "take a line of the smaller tree that the hypothesis gives, put in one leaf or a true pair, v stays on slot 0" can reach all trees from finitely many. This holds however strong the hypothesis is, and also if it promises several kinds of line at once: take C to be all of them together.

## 7. What is argued, and what is not ruled out

After this reading: (a), (b), (c) are complete arguments for all sizes, given the path law (**Proved**, README §29). (d) is a complete argument for all r given one finite computation, now done by two unrelated programs with different case lists. Whether that makes **Proved** is for the second referee and the author to settle.

**Not ruled out:**

* **PD, E, or the conjecture.** Paths and three-legged spiders do have graceful lines (**Classical**). Only the towers are missing.
* **Steps that move v**, to another slot or to another node. Everything here has v on slot 0.
* **Loop folds, gluing, twin or clone steps on larger sets**, or any step that changes an old bracket other than by stretching it.
* **Steps that choose a new line for the smaller tree**, not the one left by the peel.
* **Steps of three or more leaves, or a leaf with its parent.** (a) and (b) still hold for any number of leaves that do not hang on each other, so such a tower does not return to the zigzag either. The number 6 is for one or two leaves only. If new nodes may hang on each other, (a) is not argued.
* **Steps of unbounded size.**
* **Infinitely many base trees.** Taking all paths as base (**Classical**) removes the first family but not (a, 7, 1). Taking all spiders as base removes both; nothing here speaks about that.
* **Trees without long bare legs.** Both families are bare spiders. A tree with a long bare leg and bushy rest is not covered.

## 8. Commands

```sh
cd tools/meet/referee/work_trap_A; mkdir -p /tmp/w
g++ -O2 -w -o /tmp/w/allr allr.cpp; g++ -O3 -march=native -w -o /tmp/w/brute brute.cpp
/tmp/w/allr 11                                   # all r >= 11: most nodes added 6
DUMP=1 /tmp/w/allr 11 > /tmp/w/fam; DUMP=1 /tmp/w/brute leave 11 260 > /tmp/w/lin; python3 cmp.py /tmp/w/fam /tmp/w/lin 11 260
CAPS="7 1" /tmp/w/allr 60; CAPS="8 1" /tmp/w/allr 60; CAPS="6 1" /tmp/w/allr 60    # "tower:" lines, or none
/tmp/w/brute tower 3000000 45 8; /tmp/w/brute tower 3000000 94 7 1
/tmp/w/brute facts 14 2; /tmp/w/brute facts 13 3; /tmp/w/brute facts 11 4; python3 entry.py
DUMP=1 /tmp/w/allr 20 0 3 5 | awk '$2<=5' > /tmp/w/f3; DUMP=1 /tmp/w/brute leave 20 60 3 | awk '$1=="L" && NF-2<=$2+5' > /tmp/w/l3; python3 cmp.py /tmp/w/f3 /tmp/w/l3 20 60
```
