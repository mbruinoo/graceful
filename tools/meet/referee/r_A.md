# Referee report r_A: R, W3 and Lemma 1 (22 Dec 2026)

**Result.** The argued parts of [`src/w3/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md) hold after three small repairs, and so does Lemma 1 of [`src/count/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md). Nothing is FALSE.
All 3,821 cases of the one-hub statement were redone with my own code and come out the same: 3,638 by the sibling lemma, 183 by formulas.
**R was not broken**: 22,802 attack trees on 17 to 60 nodes, v of degree 3 with no leaf on it. Each one is settled, none against R.
One wording must not be used: "removing the leaves of v, p and w leaves at most 12 nodes". The 12 has to **include** the few leaves that stay (row 6).

Own code, from the definitions, in [`work_r_A`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_A). I did not open r_B.md. While fetching the branch I saw the subject line of its commit ("Lemma 1 and the implications hold, three repairs, …"); my verdicts on the arguments were formed before that.

| # | claim | verdict |
|---|---|---|
| 1 | **Lemma 1**, leaf on v | GAP REPAIRED (§1: the gap left of slot 0 has to be left out; one sentence) |
| 2 | **Lemma 1**, leaf on p | NO GAP FOUND |
| 3 | Lemma 1, consequences for W3, E4 and the infinite class at degree 4 or more | NO GAP FOUND |
| 4 | **R\* implies W3** | NO GAP FOUND |
| 5 | What a smallest counterexample to R\* looks like | GAP REPAIRED (§2: the two leaves must be counted *after* z is taken off) |
| 6 | **One hub of any size (§6)**, as worded in the write-up | NO GAP FOUND, computer-assisted. The shorter wording in my brief is a GAP; it is right with 7 in place of 12 (§3) |
| 7 | 3,638 cases by the sibling lemma | NO GAP FOUND, all redone |
| 8 | 183 cases, 366 formulas, "one large N is enough" | NO GAP FOUND, all redone; a full argument for the last step is in §3 |
| 9 | **A big hub next to v (§7)** | GAP REPAIRED (§4: why the slots can be chosen all different) |
| 10 | **Block lemma (§8)** | NO GAP FOUND |
| 11 | The explicit line of §5, k even | NO GAP FOUND |
| 12 | Ten zeros at degree 3, T′ to 15 nodes | confirmed, the same ten |

## 0. What is proved for all sizes, and what is Observation

**Argued for all sizes, no gap left:** Lemma 1. R\* implies W3. The block lemma. A big hub p next to v with v even: *for every large enough* number of leaves on p. The line for `((A)(())(()[]))`, every even number of leaves from 4.

**For all sizes, computer-assisted:** *v of degree 3 or more, p ≠ v not a leaf of T′, w a third node. Cut the leaves of w to one, those of p (other than y) and of v as far as the degree stays at least 3. If at most 12 nodes are left, y included, R holds for every number of leaves on v, p and w.* This rests on the sibling lemma ([README §28](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved** there), a finite table and 366 formulas.

**Observation only:** R and R\* for all trees.
* T′ on 4 to 15 nodes, deg v ≥ 3, p ≠ v: every case. 400,422 cases, 230,422 with p not a leaf, by my own count. The only zeros are the ten in row 12.
* Attack trees at 17 to 60 nodes (§5): a sample, not all trees.
* I did not redo T′ on 16 nodes, nor the write-up's own runs to 110 nodes.

R is **not proved** for: two or more hubs beside p and v, a rest of 13 nodes or more, or p with no leaf in general.

## 1. Lemma 1

*Leaf on v.* The write-up says the new bracket 0-(N + 1) "passes over every old gap". It does not pass over the gap left of slot 0. That gap is sorted (no bracket over it) and serves the node on slot N.
**Repair.** An insert there moves v to slot 1, so it is not one of the inserts that I counts: v must stay on 0. The gap right of slot N serves only slot 0, that is v, and p ≠ v. So every gap that counts lies between two old slots, and the new bracket does pass over it. The rest is as written. ∎

*Leaf on p.* Let y go in on slot g, length d, p on its left. The gap right of y has over it exactly the brackets that pass over y, because y is a leaf and its own bracket ends there. So it is sorted. It asks for length d + 1, and p is d + 1 away. If p is on the right, mirror this and use the gap left of y; that gap is not left of slot 0 unless y was, which is excluded. From the result one reads off y (the slot between the gap and p that touches the gap), so different starts stay different. ∎

*Checks.*

| what | cases | drops |
|---|---|---|
| I(T′ + leaf) ≥ I(T′), every (T′, v, p), p ≠ v, T′ on 3 to 14 nodes | 518,332 per kind of leaf | 0 |
| the two maps carried out on every line, T′ on 3 to 10 nodes | 128,035 ready inserts | 0 |
| the same on random lines of 12 to 60 nodes | 137 | 0 |

The case T′ on 14 nodes needs all 6,502,948,232 lines on 16 nodes. A leaf on v often leaves the count equal (1,033 positive cases at 14 nodes). A leaf on p raised it in every case where it was positive.

*Consequences (row 3).* Leaves come off v while the degree stays at least 3 (for E4: at least 4). The tree is never turned into a star, since y is not on v. The order does not matter, as Lemma 1 asks nothing of the rest of the tree.

## 2. The two short arguments

**R\* implies W3.** *First case:* a leaf y ≠ v's own, on p with another branch. Then p is not a leaf of T′, and v keeps its degree. *Second case:* every leaf not on v has a parent of degree 2. Take y off p; p becomes a leaf. Suppose w ≠ v has two leaves in T′. One of them, z, is not p, so it was a leaf of T, and w had degree 2 in T: z and its parent. But the second leaf is another child of w. Contradiction. (v is no leaf, so no parent is counted as a leaf.) So the "unless" of R\* does not apply. T is no star at v, so a leaf not on v exists. ∎

**A smallest counterexample to R\*.** First bullet: NO GAP FOUND. Second bullet, as printed: p has no leaf, *or* p has degree 2 with a single leaf z, *and another node than v has two leaves*.

The argument takes z off and applies R\* to T′ − z. There p itself is a leaf. So its parent can have two leaves in T′ − z and only one in T′, and then R\* says nothing about T′ − z. Example, y marked: `(((()[])())(())(()))`: here `()` inside the inner bracket is z, and the parent of p has one other leaf. In T′ no node but v has two leaves, in T′ − z one does. (This tree is no counterexample: 12 ready lines.)

**Repair.** Read the second bullet as: *p has no leaf; or p has degree 2 with a single leaf z, and in T′ − z some node other than v has two leaves, **p counted as a leaf***. In words: some node other than v has two leaves in T′, or the parent of p is not v and has a leaf. With this the argument is complete: otherwise R\* holds for the smaller T′ − z, and Lemma 1 puts z back. ∎

## 3. One hub of any size

**The logic.** Settle the small tree with every number k ≥ 1 of leaves on w. Then Lemma 1 adds the leaves of p and v. Lemma 1 needs nothing about w, so this order is right.

**The wording.** Up to 5 leaves stay: y, one more on p, one on w, two on v. (Two is the most for v, as at least one child of v is not a leaf.) If *all* leaves of v, p, w are removed and r nodes are left, the small tree has at most r + 5 nodes. So the shorter wording is covered for **r ≤ 7**. For r = 8 to 12 it is not covered in general.

**(a) Joint lines.** a and y have different parents, so the twin of a goes in beside a, y still comes off alone, and so does a (sibling lemma). The twin never goes in left of slot 0. My own count gives:

| | cases |
|---|---|
| small trees on 7 to 12 nodes (none on 6) | 3,821 |
| joint line with 1, 2, 3, 4 leaves on w, T to 14 nodes | 3,390 + 190 + 46 + 5 = 3,631 |
| joint line with more leaves on w (at most 12), found by exact search | 7 |
| no joint line found | 183, the same trees as in the write-up |

**(b) Formulas.** All 366 were rebuilt from the slots, compared with the named tree, and tested from the definition for *every* k with N ≤ 400: 71,150 good lines. From k = 18 on, none fails.

*Why one large N is enough, in full.* Fix the parity. Every slot is c, N − c or (N ± c)/2, with c ≤ 14, and the hub h is c or N − c.
The hub sees all slots with lengths {1, …, h} and {1, …, N − h}. So the line is graceful exactly when

```
 lengths of the few inner brackets  +  {1..c}   =   {N-c+1..N}  +  distances from h to the slots the hub does not use      (as lists with repeats)
```

Both sides are finite lists of fixed size. Each entry is c′, N/2 + c′ or N + c′ with a fixed c′ of size at most 28. For N > 128 entries of different kind are never equal. So equality at one such N means equality of the constants, kind by kind, and that is equality for every such N.
"y comes off alone" means that the line without y is graceful. That is a line of the same sort for N − 1, with constants larger by at most 1, so the same argument applies. Slots stay different for the same reason. ∎

**Small k.** T on at most 16 nodes: my table. Larger T with a formula not yet valid: 86 cases, each with a line found by exact search and checked.

## 4. A big hub next to v

The pairing, the lengths and the leaf that comes off are right. The step "choose the free numbers far apart and divisible by a high power of 2: all slots differ" needs a reason.

**Repair.** Treat the free numbers as letters. Below a node with form F, the children get b and F − b with a new letter b, or F/2.

1. *No two nodes get the same form.* On one downward path the values fall strictly, whenever 0 < b < F. Otherwise look at the last common ancestor, form F, and the two children X ≠ X′ below it. A form below X is a multiple 2^−j·X plus letters that are new below X, or only such new letters. Letters new below X do not occur below X′. So two equal forms would use none of them, and 2^−j·X = 2^−i·X′. But X, X′ are two of b, F − b, c, F − c, F/2 with b, c new letters, and no two of these are proportional. For different children of p: different letters.
2. *Numbers exist.* The conditions 0 < b < F describe an open region. Finitely many equations "form = form" do not fill it. So there is a rational point with all small forms different, and a common multiple makes all of them, halves included, whole numbers.
3. *Big slots* are N − C with different C ≥ 0, by 1. Big nodes have only pairs, so N is never halved and may be odd or even. For N > 2·(largest small slot or C) + 1, big and small slots are apart, with a free slot between them.

So a line exists for every large N, and k = N − (number of other nodes), so for every large k. ∎

Checked with my own construction: 400 trees, three values of N each, both parities. All graceful, and *every* hub leaf in the middle comes off.

## 5. Trying to break R

**Where I looked.** One hub is settled by §3. So: v of degree 3, no leaf on v, p without a spare leaf, and *several* hubs, or a large rest. The hub trees are drawn from all skeletons on at most 9 nodes with every place for the hubs, with both parities mixed. The mixed trees have arms drawn from bare legs, combs, hubs on a stick, stars of stars, legs of 2, binary trees and equal copies, with p mostly one or two steps from v.

| family | trees | nodes |
|---|---|---|
| two hubs | 5,000 | 22 to 48 |
| three hubs | 5,000 | 26 to 42 |
| four hubs | 7,749 | 28 to 42 |
| mixed arms | 3,590 | 17 to 60 |
| the thinnest families of the tables, second hub to 12 leaves, first to 50 | 1,500 | 17 to 60 |
| **all, without repeats** | **22,802** | **17 to 60** |

**22,801 have a line, checked from the definition. The last is a one-hub tree, `(((()())[])(H)(()))`, settled by its formula in §3.** No NO, none open.

* *Finders.* Mine for the hub trees ([`find.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_A/find.cpp)). For the mixed trees and a few stubborn hub trees I used the worker's `w3beam`, but trusted none of its answers: each line was checked by my code.
* *Hardest hub family:* `(((A)[])(B)(()()))`, the last open one. Its exact counts grow in both parities, for instance B = 3: 47 at A = 5 to 414 at A = 21. Joint lines at A = 9 settle B = 4 and B = 11 for all larger A.
* *Thinnest two-hub families*, 742 exact counts, 17 to 31 nodes: the least count stays 1 for `((A)(())(()[]))` with A even and 3 for `((A)(B2)(()[]))`. I saw no family falling to 0.
* The zeros of `((A)(())([]))`, A = 8, 10, 12, 14, and `((A)(B3)([]))`, A = 8, 10, were found again by a second exact search. All have p a leaf.

## 6. Notes line by line, the rest

* **Block lemma.** w lies t slots from the throat and b has t slots of B behind it, so the joining bracket has length t + (|B| − 1 − t) + 1 = |B|. Brackets of H grow by |B|. All of them pass over the whole of B's slots on w's side of b, so over y. y stays a leaf because y ≠ b. v stays on 0, as B goes in to its right. All pairs with H to 6 and B to 7 nodes, at most 11 together: 13,580 glued lines, 0 wrong.
* **Explicit line of §5.** The lengths N, N − 1, N − 2, N − 3, 1 and N/2 − 1 are used once. Hub leaves on 3 … N − 3 without N/2 give 2 … N − 4 without N/2 − 1. A hub leaf on s passes over N/2 exactly when s < N/2, and that is when it is longer than y's bracket. Checked for even k from 4 to 600. "Exactly one ready line at every size" remains an **Observation**.
* **The ten zeros.** T′ on 8, 9, 10, 11 and 13 nodes: one each. On 12 and 15: two each. On 14: one. Same trees as printed, always p a leaf and another node than v with two leaves. No zero at degree 4 or more.

## 7. Limits of this report

No literature search. Not refereed: the write-up's §4 rules, its larger runs, and the refutations by `zcert.py`. "NO" answers rest on my exact search, not on a separate proof check. The large tables use 64-bit hashes; the number of keys found matched the independent list of trees at every size, so no collision was seen.

## 8. Commands

```sh
cd tools/meet/referee/work_r_A; mkdir -p out; g++ -O3 -march=native -fopenmp -o out/tab tab.cpp; g++ -O3 -march=native -fopenmp -o out/find find.cpp
for n in 4 5 6 7 8 9 10 11 12 13 14 15 16; do out/tab $n > out/t$n; done      # 16: 25 minutes on 4 shared cores; 14: 10 seconds
for n in 6 7 8 9 10 11 12 13 14; do out/tab $n J > out/j$n; done
for n in 4 5 6 7 8 9 10 11 12 13 14 15; do python3 lemma1.py $n out; done; python3 zeros.py out 5 16; python3 lemmas.py
python3 cores.py out > out/never; python3 forms.py ../../../../src/w3/forms/formulas.txt 400 > out/need; sed 's/{}/()/' out/need | out/find first 50 | python3 chk.py
python3 attack.py 9 3 '6,6,6;6,6,7;13,14,3;12,14,4' | python3 pick.py 5000 1 | out/find rand 1.5 | python3 chk.py      # also 2 and 4 hubs
python3 grid.py 16 6 | out/find count 20 | python3 chk.py; python3 grid.py 50 12 | python3 pick.py 4000 3 | head -1500 | out/find rand 2 | python3 chk.py
python3 mixed.py 1200 17 60 1 | W3BEAM .3 | python3 w2.py | python3 chk.py      # W3BEAM = src/w3/w3beam.cpp compiled; seed 2 with 2400 trees; open ones: more seconds, other seeds, twin.py
```
