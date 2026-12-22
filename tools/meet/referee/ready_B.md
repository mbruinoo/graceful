# Referee B on `src/ready`: cones, five inner nodes, and why one leaf is not enough

**Result.** The claim stands. For every tree T′ with at most 5 inner nodes, every root v of degree 3 or more and every other inner node p, some graceful labelling of T′ with v on 0 is ready for a new leaf at p. My own solver (no z3) finds that the stored lines cover every choice of leaf numbers for all 39 skeletons, and no attack found a tree without a line. One argument in §4 had a hole. It is closed below for all sizes. One sentence of §3 that it leaned on is false, with an 8-node counterexample.

**Literature in one line.** That these trees are *graceful* is **Classical**. That *any branch node can be on 0* is partly known. That the labelling is *ready at p* was not found.

Refereed: [`src/ready/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/WRITEUP.md) §1, §2, §4. My code is in [`work_ready_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B). It was written from the definitions, and of the worker's files it reads only the certificates in [`cert/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/ready/cert). I read the worker's checker only after my own coverage result. I have not opened a report by referee A.

| # | claim | verdict |
|---|---|---|
| 1 | §1, Lemma 1 (cones) | **NO GAP FOUND** (two half-sentences worth adding, §1 below) |
| 2 | §1, leaves on v and p are free | **NO GAP FOUND**, given Lemma 1 of [`src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md) |
| 3 | §2, all 39 skeletons to 5 inner nodes are settled | **NO GAP FOUND** (computer-assisted; second solver agrees) |
| 4 | §2, 43 of 75 skeletons with 6 inner nodes | **NO GAP FOUND** (the same) |
| 5 | §2, the consequence for T | **NO GAP FOUND** |
| 6 | §4, Lemma 2, "why not one leaf" | **GAP REPAIRED in full** (§5 below) |
| 7 | §4, Lemma 2, "why two leaves" | **NO GAP FOUND** |
| 8 | §3, "asking for both is the same as a line of T from which y and z each come off alone" (used by 6) | **FALSE** for a single line; smallest counterexample 8 nodes |

Rows 3 and 4 rest on a computer. I know no way to read the cover as a picture.

## 1. Lemma 1, line by line

1. *Doubling D₁ gives a graceful line, and every old clean set stays clean, D₁ and {y} included.* This is (b) and (c) of the clone lemma ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved**). It holds for sets of any size, and for sets that overlap. The copies must go *immediately* beside their originals, which matters from 3 leaves on. The certificates for `(()()[()])` use such sets, so the word belongs in the lemma.
2. *Any number, any order.* After a doubling the sets D₁, …, D_r are still there as sets of old leaves, still clean. So the next doubling has the same hypotheses. Each doubling of D_i adds d_i(w) leaves to w, because a copy hangs on the same node.
3. *v stays on 0.* Something could go left of slot 0 only beside a leaf on slot 0. Slot 0 holds v, which has degree at least 3 and is not a leaf.
4. *From T to T′.* y is still clean at the end, so taking it out leaves a graceful line of the enlarged T′ that is ready at p. The degree of v and the inner nodes do not change, so R speaks about that tree.
5. "None containing y or a leaf of v or p" is not needed for the truth of the lemma. It only keeps the bookkeeping simple.

*Leaves on v and p.* A leaf on v at the far end is an arc over everything. A leaf on p goes beside y. Both keep y clean and leave the other nodes alone, so the least numbers are enough: on v, 3 minus its inner neighbours (never below 0); on p, 1 if p is an end of the skeleton, else 0. All stored lines sit exactly at these least numbers.

*Check by brute force* ([`lemmas.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/lemmas.py)): every graceful line T on 5 to 11 nodes with v on 0 and a clean y, every clean set of every size (1 to 5 leaves). 12,943 doublings, 0 violations.

## 2. The certificates and the cover

* **Skeletons.** My own list has 1, 3, 9, 26, 75 of them for 2 to 6 inner nodes, the same as the write-up.
* **Lines.** Every stored line passes from the definition: right leaf numbers, v on 0, T graceful, T − y graceful, y clean. 0 faults. (`tri.txt` has 34 lines but 32 different labellings, so the write-up's 824 is right.)
* **Clean sets.** Recomputed: all sets of 1 or 2 leaves, and each larger set that a certificate names. All named sets are clean.
* **Cover** ([`cover_b.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/cover_b.py)). Split the leaf numbers by remainder mod M. Take away one cone at a time. What is left is a finite list of regions with whole-number inequalities. A region is dropped only when a finite search shows that it holds no whole-number point.

| inner nodes | skeletons covered | M needed |
|---|---|---|
| 2, 3, 4 | 1, 3, 9: all | 1 or 2 |
| 5 | 26: all | 1 or 2; **6** for `(()()[()])` |
| 6 | 43 of the 43 with lines | 1 or 2 |

M = 6 for `(()()[()])` is the write-up's "every third place" seen from the other side. With 6 inner nodes, five skeletons first looked uncovered to my solver. That was my solver's fault: it used only independent directions. With all combinations of directions they are covered ([`six.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/six.py)).

**The solver can say no** ([`controls.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/controls.py)). On 120 skeletons with lines removed at random it said "covered" 59 times and "uncovered" 61 times. A plain count in a box found no hole in any of the 59.

## 3. The attack

No counterexample.

| attack | size | trees without a line |
|---|---|---|
| leaf numbers from 0, 1, 2, 3, 4, 5, 29, …, 1,000,000,007 in every mix; random to a million; near-equal; the ray (a, a + 2, 2a − 12) in every order; 5 inner nodes | 173,637 vectors, membership only | 0 |
| random leaf numbers, trees to 300 nodes, built and tested | 2,000 trees | 0 |
| v and p at their least numbers, the others 0 to 2 except one or two huge ones, to 300 nodes, built and tested | 2,000 trees | 0 |

"Built and tested" ([`build.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/build.py)) means: choose a cone that holds the vector, carry out the doublings in random order, then forget where the line came from. Count the leaves on each node. Check that v is on 0 and the lengths are 1 to N once each. Open every slot in turn until a new leaf at p gives a graceful tree. In the first 2,000 trees v had degree 3 and no leaf 57 times, and p had no leaf 276 times. The second 2,000 were made for those cases.

## 4. What is false in §3

The write-up says: M ready at p, z clean in M, and M − z ready at p, is the same as one line of T from which y and z each come off alone. The hidden assumption is that M and M − z are ready through the *same* gap. They need not be.

Smallest case, 8 nodes: M has arcs 0-7 0-6 0-5 1-5 0-3 4-6 1-2, with p on 5 and z on 3. M takes the new leaf only on slot 3. M − z takes it only on slot 1. There is no common line of T.

This happens for 5 of 323 triples (M, p, z) at 8 nodes, 35 of 1,946 at 9 and 258 of 12,150 at 10 ([`samegap.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/samegap.py)). It changes no row: to 10 nodes, every (T′, v, p) with a one-leaf step also has a common line. **Observation**, n ≤ 10. The sentence should be weakened to that. The one-leaf counts of the table in §3 agree with mine for 8, 9 and 10 nodes (57, 189 and 617 rows reached).

## 5. Lemma 2, repaired

*The hole.* The write-up excludes a leaf z of h by the two-stars lemma, which speaks of y and z on one line of T. By §4 above, M and M − z could be ready through different gaps, and then the two-stars lemma says nothing.

*The repair.* T′ is v with a leaf x, a node h with A ≥ 2 leaves, and p with one leaf q. Let M be a line of T′ with v on 0 from which a leaf z of h comes off alone. **Claim: if M is ready at p, then A is even, z lies right of h, and M − z is not ready at p.** That proves "not one".

Letters stand for slots. The slots are 0 to B, where B = A + 4. Z is the set of slots of the A + 1 star leaves. A neighbour of v on slot w has length w, so Z is also the set of lengths of the star arcs. Two facts about a clean leaf s with arc length e: exactly (number of arcs) − e arcs pass over s, and a neighbour of v on w passes over s exactly when w > e.

**Case z > h.** Over z pass at most one arc for each slot right of z, plus one more if q < z < p. The count asks for B − z + h. So h = 1, q < z < p, and every slot right of z counts. The other leaves of h have lengths s − 1, so s − 1 is in Z for every s in Z except q. Hence Z is the run q, …, q + A, and the length left over gives p = 2q + A. As p ≤ B, q = 2. So the line is

```
B_A:   h on 1,  q on 2,  leaves of h on 3 … A+2,  x on A+3,  p on A+4
```

A new leaf on slot g with 3 ≤ g ≤ A + 3 has A + 6 − g arcs over it and needs g. So g = A/2 + 3, and A is even. The other gaps fail: slot 1 has 3 arcs over it and needs 1; slot 2 has A + 2 and needs 2; slot A + 4 has 2 and needs A + 4; slot A + 5 has none and needs A + 5. So **B_A is ready at p only for even A.** Taking z out gives B_(A−1), and A − 1 is odd. Not both are ready.

**Case z < h.** I show that M is not ready at p. Here e = h − z. Let k be the number of v's neighbours below z. No neighbour of v lies between z and e. Counting the arcs over z gives h = A + 2 + 2k + δ, where δ = 1 if q and p are both below z, −1 if p < z < q, and 0 otherwise. Since h ≤ B, and one of x, h, p is on B, only these are left:

* (F0) k = 0, h = A + 2, and one of x, p is on B;
* (Fa) x < z < p, h = B;
* (Fb) p < z < q, h = A + 3, x = B.

Suppose y goes in at p with length d, giving a line L. Write y, p′, x′, h′ for slots in L, whose last slot is A + 5. The same count over y gives:

* (i) y < p′, y < h′: p′ = A + 3 + 2k′, where k′ counts v's neighbours below y;
* (ii) h′ < y < p′: p′ = 2y ± 1;
* (iii) p′ < y < h′: p = 2y − 2k′ − A − 3 ± 1, and 2p < y;
* y right of both h′ and p′: impossible.

*(F0).* Here x and p are both above z and above e, so 2x and 2p are at least h + 2.

* (i), k′ = 0: p = A + 2 = h, impossible.
* (i), k′ = 1: p = B, x < y and x < d = h + 3 − y, so 2x ≤ h + 1. Contradiction.
* (ii): h < d ≤ y + 1 and h < y give p′ ≥ 2h + 1. But p′ ≤ h + 3, so h ≤ 2. Contradiction.
* (iii): y > 2p ≥ h + 2, but y < h′ = h + 1. Contradiction.

*(Fa).* Here x < z and x < B − z, so 2x ≤ B − 2. Also p > z and p > B − z, so 2p ≥ B + 1.

* (i), k′ = 0: p = A + 2, y ≤ x and x + 1 > d = B − 1 − y, so 2x > B − 2. Contradiction.
* (i), k′ = 1: p = B = h, impossible.
* (ii): needs h < p, impossible.
* (iii): k′ = 2 and 2p < y give 3p < B + 4. With 2p ≥ B + 1 this gives B < 5, but B ≥ 6. Contradiction.

*(Fb).* The star arcs of h have lengths A + 3 − s, and the arc p–q has length q − p. Together they must fill Z, which is 1, …, A + 2 without p. So the two sets {A + 3 − p, A + 3 − q} and {p, q − p} are equal. If p = A + 3 − q, then q − p = A + 3 − p and q = A + 3, impossible. So 2p = A + 3 and 2q = 3p, and p is even.

* (i): y < p′ and p is the lowest neighbour, so k′ = 0 and p = A + 2. But p < z < h = A + 3, impossible.
* (ii): needs h < p, impossible.
* (iii): k′ = 1 gives p = 2y − A − 5 ± 1 = 2y − 2p − 2 ± 1, which is odd. Contradiction. ∎

*Check* ([`lemma2.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_ready_B/lemma2.py)): every line of T′ with v on 0 for A = 2 to 60 (1,163 lines, 13,279 clean leaves of h). The case list, "ready only in the first case" and the parity rule each hold with 0 exceptions, and M and M − z are never both ready. *For A = 1* taking the leaf of h changes the skeleton, and the lemma rightly leaves it out.

*"Why two" holds.* In both base lines, A = 2 and A = 3, two leaves of h are clean. The case A = 3 goes down to A = 1, which is legal.

## 6. Literature

How far the search went: seven web searches; Gallian's survey, 29th edition, as full text (tree section and tables); Superdock's thesis as full text (searched, relevant sections read); Liu's paper and Younso's threshold paper as text (statements and related-work sections); the abstracts on Younso's author page. **Not opened:** Van Bussel 2004, Hrnčiar and Haviar 2001, and Wang et al. 2015 (read only as quoted by others), and Wu's preprint. So "not found" below means a moderate search. It is not a claim of novelty.

**(a) "Every tree with at most 5 inner nodes is graceful": follows from known results. Classical.** With at most 4 inner nodes the diameter is at most 5, and all such trees are graceful (Hrnčiar and Haviar, Discrete Math. 233 (2001) 133–150, as listed in [Gallian's survey](https://www.combinatorics.org/files/Surveys/ds6/ds6v29-2026.pdf) §2.1). With 5 inner nodes the diameter is 6 only when the inner nodes form a path. That is a caterpillar (Rosa 1967). All others have diameter at most 5. I found nobody who states it by number of inner nodes; the combination is mine and takes one line.

**(b) The same with 6 inner nodes is probably known too.** The diameter is then at most 7. Gallian's table lists "Diameter < 8" as graceful, citing Wang, Yang, Hsu and Cheng, Appl. Anal. Discrete Math. 9 (2015) 1–12. His text says only that they verify their *equivalent versions* of the conjecture for diameter at most 7. A paper of 2014 ([arXiv:1402.6570](https://arxiv.org/abs/1402.6570)) still called diameter 6 open. I could not open the 2015 paper, so I would not cite it for this.

**(c) "Any branch node can be on 0": partly known.**

* *Diameter at most 4* (skeleton one node, one edge, or a star): Van Bussel (Discrete Math. 277 (2004) 193–218), as quoted in [Superdock, arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Theorem 2.57. Every node can be on 0 unless the tree is in his family D′. The quotation does not say which nodes fail in D′.
* *Caterpillars:* a node at the greatest distance from some other node, or a neighbour of one, can be on 0 (Hrnčiar and Haviar, quoted as Superdock's Theorem 2.13). For an inner node in the middle, only special classes were found.
* *Many leaves on v itself:* [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) (15 Dec 2026, preprint), Corollary 1.5: v can be on 0 when the number of edges is at least 10^106 times the number of old edges and leaves elsewhere. Superdock's Corollary 5.10 is the earlier form without a number.
* *Not found:* the middle nodes of caterpillars with 4 or 5 inner nodes in general, and the skeletons of 5 nodes with one branch (diameter 5). Van Bussel's conjecture that D′ holds all exceptions covers trees outside D′.

**(d) "Ready at p" was not found.** The closest is the rule for putting a leaf in ([Younso, hexagon:2612.01478v1](https://hexagonmath.org/2612.01478v1), already credited in README §24).

**(e) Close relatives the notebook should know: few inner nodes and many leaves.** These are the asymptotic side of the same question. They are all preprints from the last month.

| source | statement (h inner nodes, N edges) |
|---|---|
| [Younso, hexagon:2611.01141v1](https://hexagonmath.org/2611.01141v1) | graceful when N ≥ 3,955,201 h⁷ |
| Wu, aiXiv:2612.04431v2, as quoted by Liu | graceful when N ≥ 2⁴⁴ h², or when two inner nodes have at least 1568h + 2 leaves each |
| [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) | graceful when N ≥ 10^1500 h, or N ≥ 37,000,000 h² |

So, for each fixed number of inner nodes, these preprints leave only finitely many trees open for *gracefulness*. They bear on the write-up's "a counterexample cannot hide in large leaf numbers". They do not give v on 0 in general, nor readiness, so R for the 32 open skeletons does not follow. I did not check their proofs.

## 7. Suggested edits to the write-up

1. §1, Lemma 1: "a copy *immediately* beside each leaf".
2. §2: say that gracefulness alone is **Classical** for at most 5 inner nodes. What the cones add is v on 0 at any branch node, and readiness at p.
3. §3: replace "is the same as" by "follows from", with the 8-node example.
4. §4: use the repair of §5 above.
5. "No literature search was made" can now point here.

## 8. Commands

```sh
cd tools/meet/referee/work_ready_B
python3 t0.py; python3 cover_b.py 2 3 4 5        # lines and cover: under 10 seconds
python3 build.py 2000; python3 build.py 2000 awk; python3 lemma2.py 60; python3 samegap.py 10     # under 10 seconds each
python3 lemmas.py 11 13; python3 six.py          # about 40 seconds and 1 minute (4 cores)
python3 controls.py                              # about 3 minutes
```
