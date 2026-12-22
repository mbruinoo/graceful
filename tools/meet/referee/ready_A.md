# Referee A on `src/ready`: cones, R to 5 inner nodes, and the single-leaf step

Independent of the other referee: `ready_B.md` and its work folder were not opened. Code: [`work_ready_A/`](work_ready_A/), written from the definitions, nothing copied or imported (I had read the worker's `check.py`, `checktri.py`, `checktri2.py` before writing it). Refereed text: [`src/ready/WRITEUP.md`](../../../src/ready/WRITEUP.md) §1, §2, §4.

## Verdicts

| item | verdict |
|---|---|
| **Main claim (§2).** R holds for every T′ with at most 5 inner nodes, all leaf numbers | **NO GAP FOUND.** All 824 stored lines right, all 39 skeletons covered by my own cones; z3 and cvc5 both say nothing is left out, and a direct fill of a box agrees |
| **Lemma 1 (§1)**, doubling keeps *ready at p* | **NO GAP FOUND.** It even holds without the restriction "no leaf of v or p, not y" |
| Skeleton list 1, 3, 9, 26 (and 75) | **Right**, made twice in different ways |
| **Lemma 2 (§4)**, "why not one" | **GAP REPAIRED.** The statement is true for every A ≥ 1; the argument rests on a sentence of §3 that is **false**. Full argument below |
| Lemma 2, "why two" | **NO GAP FOUND** |
| **§3, "Asking for both is the same as asking for a line of T from which y and z each come off alone"** | **FALSE.** For a single line at 8 nodes; for a whole row at 11 nodes: `((())(())(())(()[()]))` |
| Status wording "computer-assisted, for all leaf numbers" | **Earned**, with the wording at the end |

## 1. Lemma 1, line by line

T = T′ + y. "T′ is ready at p" is the same as "T has a graceful line with v on 0 in which {y} is clean", where y ≠ v, so taking y out leaves v on 0.

1. *One doubling.* D clean on T. Clone lemma (b): the new line is graceful. (c): {y} is a clean set of the old line, so it is clean on the new one. That is all "ready at p" asks. The clone lemma has no condition on where D sits, so nothing else is needed.
2. *Special places.*
   * **D has a leaf of p.** p's leaf number grows; y is still clean. Fine.
   * **D has a leaf of v.** v is on 0, so its leaves are on the right and the copies go further right. Fine.
   * **D contains y.** Then y stays clean, being a clean set of the old line. This is the free growth of p (D = {y}).
   * **A leaf of D is beside y.** Say y is on slot g and d on g + 1. If d's copy goes between them, it lies beyond d as seen from d's node. An old edge passes over the copy iff it passes over d, so y's edge gets the right count. Two copies can fall in one gap (d on g with its node on the left, d′ on g + 1 with its node on the right): each is put immediately beside its own original, order d, copy, copy′, d′. Neither new edge passes over the other's copy unless it passed over the other original. This is the word "immediately" in README §29, and `lemma1.py` and `grow.py` do it that way.
3. *v stays on 0.* A copy lands immediately beside a leaf on slot 1 or more, so on slot 1 or more.
4. *Repeating.* After doubling D₁, all of D₁, …, D_r and {y} are clean again, so the step can be repeated in any order, also when sets share leaves. The leaf numbers add up as stated: only leaves are copied, so inner nodes and their edges do not change, and v's degree does not fall.
5. *Free leaves of v and p* (Lemma 1 of `src/count`). On v: the new edge 0–(N+1) is the longest and passes over everything, so every clean set stays clean. On p: D = {y}. Both fine in any mixture with the doublings.

**Checked:** every graceful line of every tree on 3 to 8 nodes, any node on 0, every clean set of any size, every clean y: 6,472 doublings, 22,018 (doubling, y) pairs, of them 13,496 with D on p, 8,931 with D on the node on slot 0 and 10,604 with a leaf of D beside y: 0 wrong (`lemma1.py 8`).

## 2. Skeletons

`skel_check.py` keeps every parent function that is a tree and sorts by a canonical form: **1, 3, 9, 26**. A second count with networkx (trees, then v and p, up to isomorphism) gives 1, 3, 9, 26, 75.

* **p** runs over every node other than v. v ≠ p is needed for R, so one inner node (a star) has no case.
* **v of degree 3 or more:** least number of leaves on v is max(0, 3 − its skeleton neighbours). It is 0 for the four skeletons where v has 3 or more, and these are present.
* **Zero leaves** are allowed exactly on nodes with a child in the skeleton. A node at the end of the skeleton needs 1 or it would be a leaf; p there needs 1 as well (R is about p inner *in T′*). `base.least` states this, and every stored line has v and p exactly at the least and the others at least there.

## 3. Lines, cones, coverage

`cover.py s 2 B`, for s = 2, 3, 4, 5. Each line: graceful, a tree, v on 0, T′ graceful after y is out, {y} clean, deg v ≥ 3 in T′, p inner in T′. Clean sets are listed again by counting c(β) and r(β) for all sets of 1 and 2 leaves off v and p; the 98 larger or repeated sets named in `tri.txt` are each checked. A cone is base + all sums of the directions, under all symmetries of the skeleton.

| inner nodes | skeletons | lines | z3: a place left out? | cvc5 | box filled directly | missed |
|---|---|---|---|---|---|---|
| 2 | 1 | 1 | none | none | one place | 0 |
| 3 | 3 | 6 | none | none | 61 each | 0 |
| 4 | 9 | 66 | none | none | 61² each | 0 |
| 5 | 26 | 699 + 52 | none | none | 51³ each; `(()()[()])` 161³ | 0 |

* **My inequalities.** Take a largest set of independent directions, solve h − base = Σ m_i g_i over the fractions, ask m_i ≥ 0 and whole. Such a place is in the cone, so using these only is safe. The same text goes to both solvers. The box does not use the inequalities at all: it starts at the base and adds directions.
* **Does the test see holes?** Yes. Without `tri.txt` the hard skeleton is open for both solvers and the box. With one random line left out of each 5-node skeleton, 25 of 26 become open, by z3, cvc5 and the box alike (`control.py`).
* **Six inner nodes, also re-run:** 43 of 75 settled, the worker's number, by both solvers and a 15⁴ box (`cover.py 6 2 14` gives 37, `six.py` the other 6, where my inequalities needed one more direction). The other 32 have no line in `cert/s6.txt`. That R holds for them was not looked at.
* **`tri.txt`** has 34 rows but 32 lines: two lines are written twice with their sets grouped differently.
* **Not needed:** the lines for `(()()[()])` in `s5.txt`; `tri.txt` with `tri_other.txt` is enough.
* **Trust that remains:** "all leaf numbers" beyond the box rests on two solvers agreeing on one encoding of mine, and on the worker's z3 run with another. No solver-independent certificate was made.

## 4. Brute force and big trees

* `brute.cpp` takes no lemma and no stored line. For **every** T′ with 2 to 5 inner nodes and at most 18 nodes (5 inner nodes: at most 20), every v of degree 3 or more, every inner p and all leaf numbers, v's and p's included, it finds a line, checked again from scratch: **0 without a line**. At 18 nodes: 14, 273, 3,120 and 21,868 choices of leaf numbers for 2, 3, 4, 5 inner nodes (mirror images counted separately); at 20 nodes 40,677 for 5 inner nodes.
* `grow.py 2000 150 5`: 2,000 random members, T′ on 20 to 150 nodes (476 with 120 or more). For each: find a stored line whose cone holds it, do all doublings one after another in random order, add the leaves of v and p in between, then check on the finished tree that it is the tree asked for, graceful, v on 0, y alone. 119,297 steps, **0 wrong**.

## 5. Lemma 2: the gap and the repair

**The gap.** The write-up says that a leaf z of h "would have to come off alone from the same line of T as y". A step (§3) only asks that L′ is ready at p, z comes off L′, and L′ − z is ready at p. L′ − z may be ready through **another gap**; then no line of T need have both. §3 claims this cannot happen. It does:

* **8 nodes, one line.** Edges 0–7 0–6 0–5 1–5 0–3 4–6 1–2, p on 5, z on 3. L′ is ready at p in the gap left of slot 3 only. After z is out it is ready in the gap left of slot 1 only. In the line of T, z does not come off.
* **11 nodes, a whole row.** `((())(())(())(()[()]))` has a one-leaf step, for example edges 0–1 0–6 0–9 0–10 1–4 2–7 2–10 3–10 5–9 6–8, p on 2, z on 5. But in none of its 4,368 lines of T (nodes told apart) does a second legal leaf come off alone together with y (`row11.py`, separate from `rows.py`).

Rows without a one-leaf step, by the two readings (`rows.py 12`):

| nodes of T′ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|
| step as defined in §3 | 1 | 2 | 4 | 7 | 16 | 19 | 29 | 32 |
| y and z both alone in one line of T | 1 | 2 | 4 | 7 | 16 | 19 | **30** | **35** |

The first row agrees with the table of §3 from 7 to 12. So that table stands; the sentence "the same as" does not.

**Repair (complete).** *Let T′ = `((A)[()]())`, A ≥ 1. If L′ is a line with v on 0, ready at p, and a leaf z of h comes off alone from L′, then L′ − z is not ready at p.*

Slots of L′ are 0..N, N = A + 4. The letters h, p, l (leaf of p), s (leaf of v), z also stand for their slots in L′. The new leaf y goes in on slot g ≥ 1, giving L with slots 0..N+1. H_L and H_R are the numbers of leaves of h left and right of z, H_L + H_R = A − 1. z alone means that exactly N − |h − z| edges pass over z. Every slot has one edge to its parent; count those that pass over z. [X] is 1 if X is true, else 0.

*Case 1: z > h.* Over z pass the edges of all slots right of z, except that of l when z < l and z < p, and also that of l when l < z < p. So N − z + h = N − z + [l < z < p] − [l > z and p > z], hence **h = 1 and l < z < p**. The leaves of h have lengths q − 1. So the lengths 1, p, s, p − l are together N, p − 1, s − 1, l − 1. Adding up, p = N + 2l − 4. As p ≤ N and l ≥ 2: l = 2, p = N, then s = N − 1. **One shape only:** h = 1, l = 2, leaves of h on 3..N − 2, s = N − 1, p = N. When is it ready at p? y on slot g is alone iff exactly g edges pass over it.

* g = 1: three do (h, p, s). g = 2: A + 3 do. g = N: two do. g = N + 1: none does. All wrong, since N ≥ 5.
* 3 ≤ g ≤ N − 1: p, s, l and the N − 1 − g leaves of h from g on, N + 2 − g in all. So g = (N + 2)/2 and N is even.

L′ − z is the same shape with N − 1 in place of N. One of N, N − 1 is odd, so L′ and L′ − z are never both ready.

*Case 2: z < h.* If z is alone in L too, then so is y, against the two-stars lemma (README §29). So z stops being alone when y goes in. By the survival rule (README §29; z is not p) both or neither hold: the gap is under z's edge; z is under y's edge.

If y > p, then h > y: otherwise the edges over y end on different slots right of y, at most N + 1 − y of them, but N + 1 − (y − p) are needed. So four orders are left:
(a) p < z < y < h; (b) p < y < z < h; (c) y < p < z < h; (d) z < h < y < p.
(y > p gives "both" (a) or "neither" (b). y < p cannot give "both"; "neither" gives (c) if z > y and (d) if z < y.)

*Orders (a), (b), (c), where p < z < h.* Over z pass the edges of all slots right of z except H_R, and H_L from the left: h = 2z + H_R − H_L. Left of z are z − 1 slots besides 0, so H_L = z − 2 − [s < z] − [l < z]. Together h = N − 1 + 2([s < z] + [l < z]). As h ≤ N: **h = N − 1, and s, l > z.** Length N can only be 0–N, so s = N. The leaves of h fill all slots 1..N − 2 but p and l, with lengths h − q. So {p, l − p} = {h − p, h − l}. The match p = h − l would give l − p = h − p, l = h, impossible. So p = h/2 and l − p = h − l: **p = 2k, l = 3k, h = 4k, s = 4k + 1.**

* (a), (b): y > p. The edge 0–p does not pass over y, so it is shorter than y's: p < y − p, y > 4k. But y < h, and h is now on 4k + 1. Impossible.
* (c): y < p. In L: p = 2k + 1, last slot 4k + 2. Over y pass the edges of p, h, s and of the y − 1 leaves of h left of y: y + 2. Needed: 4k + 2 − (2k + 1 − y) = 2k + 1 + y. So 2k = 1, impossible.

*Order (d), z < h < p.* Over z pass the edges of all slots right of z except H_R and except l's when l > z; from the left H_L, and l's when l < z. So h = 2z + H_R − H_L + [l > z] − [l < z], and H_L = z − 1 − [s < z] − [l < z]. Together h = N − 2 + 2[s < z]. As h < p ≤ N: h = N − 2. Now y in L, h < y < p: all edges from the right pass over y except l's when l > y; from the left only l's. So y's length is y + 1 or y − 1, and p = 2y ± 1. In L, y ≥ N − 1 and p ≤ N + 1. So 2(N − 1) − 1 ≤ N + 1, N ≤ 4. But N = A + 4 ≥ 5. Impossible. ∎

With the legality remark of the write-up (the leaf of v and the leaf of p must stay) this gives Lemma 2's "not one", for A = 1 too. One reader so far: me.

**Checked:** all lines of T′ for A = 1 to 60: no one-leaf step (`sec4.py 60`). For A to 40, every ready line with a clean leaf of h has the shape of Case 1, A even, and is not ready afterwards (`repair.py 40`).

**Why two.** Both written lines are right. A = 2: clean pair {1, 5}. A = 3: clean pairs {2, 6} and {3, 6}. Taking the pair out of A = 3 gives A = 1, legal and ready. For A ≥ 4 the copies of the last doubling are the pair. Carried out 60 times from each, to 128 and 129 nodes: 0 wrong. Taking the pair out of A = 2 makes h a leaf; the lemma rightly starts at A ≥ 3.

*Reading.* The last line, "an induction for R has to put in pairs, or re-number, for ever", should say "or legs, or larger sets, or branches": Lemma 2 excludes only single leaves. For this family legs and branches are not there to lift legally, but larger sets are.

## 6. Is "computer-assisted, for all leaf numbers" earned?

**Yes.** The human part (Lemma 1, the clone lemma, the free leaves of v and p) is written and covers all sizes. The machine part is finite: 824 lines, and a statement about whole numbers with linear conditions and remainders, which both solvers decide completely. Nothing rests on "checked to n".

Suggested wording: **Proved (computer-assisted)**: *R holds for every T′ with at most 5 inner nodes; 824 stored lines, coverage by z3 and cvc5.* By CLAUDE.md that word needs the second referee as well.

Corrections asked for:

1. §3: withdraw "the same as asking for a line of T …". Single leaves fail for 28 legal rows at 11 nodes in the sense of the table, 29 in the sense of that sentence.
2. §4: replace "why not one" by §5 here, or cite it.
3. §2, "a proof by z3" can now say "by z3 and cvc5".

## 7. Not re-run

* The 32 open skeletons with 6 inner nodes, and the worker's searches there.
* §3 beyond 12 nodes, the other rows of its table, the larger trees; §5 (towers, pieces) entirely; the finders (`skel.py`, `gline.cpp`, `tri.py`): how lines were found does not matter, only that they are right.
* The worker's `check.py`, `checktri.py`, `checktri2.py` were read, not run. Their cones use fewer combinations than allowed, which is safe.
* The clone lemma, the survival rule and the two-stars lemma are taken as **Proved** in README §29. The clone lemma was tested again above, to 8 nodes.
* No literature search.

## Commands

```sh
cd tools/meet/referee/work_ready_A      # pip install networkx numpy z3-solver cvc5
python3 skel_check.py; python3 lemma1.py 8
for s in 2 3 4; do python3 cover.py $s 2 60; done; python3 cover.py 5 2 50; python3 box3.py; python3 control.py
python3 cover.py 6 2 14; python3 six.py
python3 grow.py 2000 150 5; python3 equiv.py 9; python3 rows.py 12; python3 row11.py 1; python3 sec4.py 60; python3 repair.py 40
g++ -O3 -march=native -fopenmp -o /tmp/brute brute.cpp
python3 -c "from base import *; [print(s,p,*P[1:]) for s in range(2,6) for P,p in skeletons(s).values()]" > /tmp/sk.txt
for s in 2 3 4 5; do /tmp/brute $s 18 40 < /tmp/sk.txt; done; /tmp/brute 5 20 150 < /tmp/sk.txt      # the last: about 7 minutes
```
