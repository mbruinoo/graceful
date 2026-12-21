# The blocking family: a pair of twins can be cloned, and two stars stop being an obstacle

**What was found.**

1. **Clone lemma** (argued, all sizes). Call a set of leaves *clean* when every bracket passes over exactly as many of its dots as it has shorter brackets. A clean set comes off in one go, can be doubled in place, and *every other
   clean set stays clean*. One leaf gives the sibling lemma ([README §28](../../README.md#28-twins-a-leaf-that-comes-off-cleanly-can-be-doubled-in-place)). Two leaves of one star give the step b → b + 2 that single leaves cannot give (§1).
2. **This goes round the two-stars lemma.** Two stars never both peel alone, but one can use a single and the other a clean pair of its own. A few base lines then finish the family: with two spares, **every star D(L; a, b) with L ≤ 4 and every hook
   H(L; a, b) with L ≤ 4 has a buildable line that serves every star, for all a, b ≥ 1**, apart from hooks H(1; a, 1), a = 5, 6, 7 and a ≥ 10. For D(5; a, b) and D(6; a, b) the same holds if the rest need only be graceful (§2). So the induction inside the family works.
3. **LAST(2) Fails** at 22 dots, on D(5; 1, 11): v with two spares, a stem of 5 edges, stars of 1 and 11 leaves. It has 622 graceful lines, 4 of them buildable, and the leaf of the small star is last on none of the 4. b = 15 and b = 19 fail
   in the same way. "The rest only graceful" survives: 73 lines have that leaf last and 71 serve both stars (§3).
4. **All lines of F(j; 1, b), j ≤ 2, for every b** come from a finite list of formulas (§4). It shows why b even is the bad case: the small star's leaf has to sit exactly in the middle. **One spare is not enough for any even b ≥ 6**, even if the rest need only be
   graceful (argued, given the list).
5. **The hypothesis this suggests, SS₃:** *if v has two spares and every other leaf-bearing dot has at least 3 leaves, one graceful line gives each such dot a clean single or a clean pair of its own.* By the clone lemma it is enough to know it when all these dots have
   3 or 4 leaves. **Observation** there for all 599 trees on 9 to 18 dots. With 2 leaves allowed it **Fails** at 13 dots (§5).

6. **Rerooting rescues what fails with v on the end** (§8). The three trees where LAST(2) dies have universal buildable lines from other roots. That suggests **UL**, with no spares at all: *some leaf of the tree sits on the end, and one graceful line lets every other leaf be last.*

**What it does not do.** SS₃ says nothing about dots with 1 or 2 leaves, and it is not proved. It removes the number of leaves from the problem, not the shape of the tree.

**Argued** (written here, not refereed): clone lemma, coverage (§1, §2), end bound and balance equation (§4), one spare not enough (§4). **Only checked**: everything else. Expected results, written first, are in [`expected.md`](expected.md); kills in
[`kills.txt`](kills.txt). No literature search was made for any of this; no claim of novelty.

Setting: v on slot 0, class A ([README §27](../../README.md#27-a-dot-on-the-end-can-stay-on-the-end-builds-are-about-rooted-trees)). A *spare* is a leaf on v; j counts them. D(L; a, b): v, a stem of L edges to c, and on c two stars with a and b leaves. F(j; a, b) is
D(1; a, b) with j spares. H(L; a, b): c carries the star A (a leaves) and a dot d with one leaf and the star B (b leaves). A star is *served* when one of its leaves is last, alone or in a pair.

---

## 1. The clone lemma

Let D be a set of leaves of a graceful line L. For a bracket β write c(β) for the number of dots of D that β passes over and r(β) for the number of D's brackets shorter than β. **D is clean when c(β) = r(β) for every bracket β, those of D included.**
For one leaf this is rule T1 of README §24. For two leaves p, q with p's bracket the longer it says: brackets shorter than q's pass over neither, those in between pass over exactly one, longer ones over both, p's passes over q, and q's does not pass over p.

```
 a clean pair p, q of one star, and its copies (away from w)
      p' p        q' q           w
      |  └────────│──│───────────┤      in between in length: every other bracket passes over exactly one of p, q
      └───────────│──│───────────┤
                  │  └───────────┤
                  └──────────────┘
```

**Clone lemma.** *Let D be clean on L, k = |D|.*

* (a) *L − D is graceful, with the brackets in the same order of length.*
* (b) *Put beside each p in D a copy p′ on the same parent, on the side away from the parent, all at once. The new line L′ is graceful.*
* (c) *Every clean set of L is clean on L′. So is the set D′ of copies.*
* (d) *If k ≤ 2 and L is buildable, L′ is buildable. If E is a clean set of L and L − E is buildable, then L′ − E is buildable. And L′ − D′ = L.*

1. (a) A bracket β outside D gets length |β| − c(β) = |β| − r(β), which is its rank among the brackets left.
2. (b) Besides p there is nothing between p′ and the inside of p's bracket, and p has no other bracket. So an old bracket passes over p′ iff it passes over p, and its new length is |β| + c(β) = |β| + r(β). That is: every old bracket moves up by the number of
   D-brackets before it, which leaves free exactly one length straight after each D-bracket p, namely |p| + r(p) + 1. The bracket of p′ passes over what p's passes over, and over p, so it is one longer than p's new length |p| + r(p). It fills the free place.
3. (c) Let E be clean on L. Old brackets keep their order and pass over the same old dots, so the count for E is right for them. The bracket of p′ comes straight after p's in length and passes over the same old dots and p. If p is not in E, both counts for p′ are those
   of p; if p is in E, both are one more. For D′: an old bracket passes over q′ iff over q, and is longer than q′'s iff longer than q's (for q's own bracket both are false). The bracket of p′ passes over q′, q ≠ p, iff p's passes over q, and likewise for lengths.
4. (d) L → L′ is one move of class A, since both lines are graceful and k ≤ 2. For E: D′ and E are disjoint and clean on L′. Taking one out keeps the order of the brackets and which of them pass over the other, so D′ is still clean on L′ − E, and
   L′ − E − D′ = L − E. So L′ − E is one move above L − E. ∎

*Check.* `clone 10 4`: all 28,570 graceful lines on 3 to 10 dots with a fixed dot on slot 0, all 115,535 clean sets of at most 4 leaves: 0 exceptions to (a), (b), (c).

*Which pairs are left out.* Rule T4 (README §24) also allows blocks "02" between the two lengths. Such a pair peels but is not clean, and it cannot be cloned this way. F(2; 1, 4) lives on one.

**Corollary (cones).** Mark each star of a line **s** if it has a clean single, **p** if it has a clean pair of its own leaves, **c** if one of its leaves is only in a clean pair with a leaf of another dot. *If every star is marked, then adding any number of leaves
to s-stars, any even number to p-stars, none to c-stars, and any number of spares gives a tree with such a line again.* (Repeat (c); a spare on the far end is under no bracket and changes nothing.) If the base line and the rests are buildable, so are the new ones, by (d).

## 2. The family is finished from a few base lines

Each base line is written out in [`bases.txt`](bases.txt) and [`bases3.txt`](bases3.txt) and re-checked in plain Python (`bases.py check`): graceful, right shape, clean sets, and for L ≤ 4 the line and the rests buildable. Two spares; "(2,2)ps" is a line of the tree with a = b = 2, A marked p, B marked s.

| shape | base lines | all a, b ≥ 1 served, except |
|---|---|---|
| star L = 1, that is F(2; a, b) | (1,1)cc (1,2)cc (2,2)ps (1,3)sp (1,6)sp | (1, 4), which has its own line with a "02" pair |
| star L = 2, 3, 4 | (1,1)ss, one line each | none |
| star L = 5, rest only graceful | (1,1)cc (1,2)ss | none |
| star L = 6, rest only graceful | (1,1)ss | none |
| hook L = 1 (marks A, B, d) | 13 lines | (a, 1), a = 5, 6, 7 and a ≥ 10 |
| hook L = 2 | (1,1)css (2,1)ssc | none |
| hook L = 3, 4 | (1,1)sss, one line each | none |

* So F(2; a, b) needs five lines and one sporadic tree. For F(1; a, b) with a, b ≥ 2 the marks (2,2) and (2,3) already occur with one spare.
* **Three stars on c, one spare:** four lines, (3,3,3), (3,3,4), (3,4,4), (4,4,4), each marked s, p, p in some order, serve all (a, b, c) ≥ 3. (2, 2, 2) has no such line; (2, 2, 3), (2, 2, 4), (2, 3, 3), (2, 3, 4), (2, 4, 4) have one.
* **"The two stars never both peel alone" is special to L = 1.** From L = 2 on they do, already with one leaf each.
* **Left open:** H(1; a, 1). No line for a ≤ 8 marks A with s or p and serves the two one-leaf dots by clean sets of up to 3 leaves outside A (`triple.py`). Each a from 3 to 11 has a universal line (**Observation**). It is the only strand of the table without a cloning step.
* With *three* spares, stars with L = 5 and 6 are also covered by buildable lines, for all a, b (`cover.py star 3 6 22 5`).

**What made the step work.** Not a property of the tree but of the serving set: it is defined by *order only* (which brackets are longer, which pass over). Cloning keeps order, so nothing already won is lost. "Peels in some pair" is not of this kind, "clean" is.
No step that lengthens the stem was found; each L has its own base lines here.

## 3. LAST(2) fails; "the rest only graceful" does not

LAST(2): if v has two spares, every other leaf is last on some buildable line. It was true for all trees to 15 dots ([README §27, §28](../../README.md)) and on 800 larger stars and hooks.

| D(5; 1, b), two spares | b = 5 | 7 | 9 | **11** | 13 | **15** | **19** |
|---|---|---|---|---|---|---|---|
| dots | 16 | 18 | 20 | 22 | 24 | 26 | 30 |
| graceful lines | 305 | 435 | 500 | 622 | – | 862 | 1,164 |
| buildable | 6 | 6 | 6 | 4 | 6 | 4 | 4 |
| small star's leaf last, rest graceful | 48 | 56 | 68 | 73 | – | 111 | 153 |
| the same, rest buildable | 3 | 3 | 2 | **0** | ≥ 2 | **0** | **0** |
| both stars served, rest graceful | 40 | 50 | 66 | 71 | – | 109 | 151 |

* Two programs that share no enumeration agree on b = 11: `src/laststep/fam.cpp` (builds upwards) and `dchk.cpp` (places dots on slots, then peels). b = 13 is from the first only, b = 15 and 19 from the second only.
* It is the only failure among 263 stars to 22 dots and 166 hooks to 20 dots with two spares. With three spares: none among 230 stars to 22 and 109 hooks to 19.
* D(11; 1, 4), 21 dots, has no universal line with two spares either, but does satisfy LAST.
* The four buildable lines all put the big star's centre on slot 3 or 4. b ≡ 3 (mod 4) from 11 on is a guess from three cases, not a statement.

**So carry "the rest is graceful", not "the rest is buildable".** Gracefulness needs no more, and the survival rule, the throat lemma and the clone lemma use no more. Call this form U_g: *with two spares, one graceful line lets every leaf (up to symmetry) be last, the rest graceful.*

## 4. All lines of F(j; 1, b), and why b even matters

**Turn the line round.** The far end holds a neighbour of v (README §27): a spare or c. Take spares off the far end until c is there, and mirror: c on 0, v on N. So *the lines of F(j; a, b) are the lines of the cores C_i(a, b), i = 0..j, with j − i spares hung outside*, where C_i is c with three stars of
i, a, b leaves, c on slot 0 and the i-star's centre on slot N = i + a + b + 3.

**End bound.** *In a core, the centre B of the b-star is within i + a + 2 slots of an end, whatever b is.* A leaf of B has a bracket of at most max(B, N − B) − 1. The lengths above max(B, N − B) and below N, min(B, N − B) − 1 of them, must come from the i spares, the a leaves of A and the bracket c–A. ∎

**Balance equation.** B near v, B = N − β. Every ordinary leaf of B on slot s < B gives length B − s. So the ordinary slots and lengths cancel, and what is left is an equality of two short lists: *lengths of the odd brackets* (x at A, each spare, leaves of B beyond B, and c–A if A < B) = *lengths nobody ordinary makes*
(B − s for each odd slot s < B, and the slots beyond B other than A). For B near c the same with s − β. For fixed i and a the lists have bounded size, so there are finitely many ways to match them, each a set of linear equations in N and the odd slots. `classify.py` solves them all with N unknown. Hence a finite list for every b at once.

The families, a = 1 (slots counted from c; N = b + i + 4; "k" lines exist only for b in the stated class):

| core | B | A | x | spares | b |
|---|---|---|---|---|---|
| 0 | N−1 | (2N−2)/3 | (N−1)/3 | – | 0 mod 3 |
| 0 | N−1 | (N−1)/2 | (3N−3)/4 | – | 1 mod 4 |
| 1 | N−1 | 1 | N−2 | 2 | all |
| 1 | **1** | N−1 | **N/2** | 2 | **odd** |
| 1 | N−1 | 2N/3−1 | N/3 | 2N/3 | 1 mod 3 |
| 1 | N−1 | 2N/3−1 | N/3−1 | N/3 | 1 mod 3 |
| 1 | N−1 | (N−1)/2 | (3N−5)/4 | (3N−1)/4 | 2 mod 4 |
| 1 | N−1 | N/2−1 | 3N/4−1 | N/2 | 3 mod 4 |
| 2 | N−1 | 2 | N−3 | 3, 4 | all |
| 2 | **2** | N−2 | **N/2** | 1, 4 | **even** |
| 2 | N−1 | three more with thirds | | | 2 mod 3 |
| 2 | N−1 | three more with quarters | | | 3, 1, 0 mod 4 |

Besides these, isolated lines with b ≤ 5 (`classify.py` prints them). The list gives 10, 47 and 69 core lines for b = 2..18 and i = 0, 1, 2; brute force gives the same lines, 0 differences.

* **Why even.** The small star's leaf x is served on the two bold families, where the stars' centres sit at opposite ends and x is exactly half way, on N/2; for b odd some lines of the quarter families also serve it. The middle needs N even. N = b + i + 4, so b odd is served with i = 1 and b even has to wait for i = 2.
* *Parity behind it.* The lengths of a core add up to the same number as the slots, so iN + A + bB is even. For b even this forces A ≡ i (mod 2), for b odd it ties A to B instead.
* For 5 ≤ b ≤ 40 (`dchk`): F(2; 1, b), b even, has 4 buildable lines and exactly 1 universal one; b odd ≥ 7 has 5 and 2 or 3.

**One spare is not enough** (argued from the list). *For b ≥ 6 even, no graceful line of F(1; 1, b) with v on 0 lets x peel, alone or with another leaf.* Use T4: brackets shorter than both pass over neither, those longer than both over both, and those between form a word in "1" and "02". Take the five families with b even.
Write B–t for the bracket of B's leaf on t.

1. *Core 1, A = 1, x = N−2.* The bracket of length 2, B–(N−3), passes over x. So the shorter of the two is at most 2 long, and the partner is the leaf on N−3 (length 1 is c–A). Then B–t with t ≤ N−4, lengths 3 to N−4, pass over both: the word starts with 2.
2. *Core 1, thirds, N = 3k, k ≥ 5, x = k.* B–(k+1), of length 2k−2, misses x, so the partner has length at least 2k−2 and sits at k+1 or left of x. The word starts at length k with the spare's bracket (2k, 3k) and B–(2k−2): both miss both dots, "00".
3. *Core 1, thirds, x = k−1, spare on k.* The spare's bracket has length 2k and misses x. So the partner is the spare or lies left of x. The word starts with B–(2k−2), B–(2k−3): "00".
4. *Core 1, quarters, N = 4m+3, m ≥ 2, A = 2m+1, x = 3m+1, spare 3m+2.* c–A has length 2m+1 and misses x, so the partner is a leaf of B on a slot at most 2m. The word starts at m+1 with the spare's bracket, which misses both, then B–3m, which passes over x only: "01".
5. *Core 0 with the spare outside, A = 2k, x = k, B = 3k, k ≥ 3.* B–(k+1), length 2k−1, misses x, so the partner is k+1, or left of x, or the outer spare. The word starts with B–(2k−1), then (unless k = 3 and the partner is on 4) B–(2k−2): "00", or a lone "0". ∎

With two spares the bold line works for every even b ≥ 6 (it is the line of [`src/laststep`](../laststep/WRITEUP.md) §3, and the clone of its b = 6 case).

## 5. The tournament

v on slot 0, two spares unless stated; "own" = a clean single or clean pair of the dot's own leaves.

| candidate | result | smallest known counterexample |
|---|---|---|
| LAST(2), class A | **Fails** at 22 | D(5; 1, 11) |
| LAST(3), class A | **Fails** at 24, and LAST(4) at 26, on two bare legs (reported by the `src/bigpar` worker, not re-run here); true on 230 stars to 22, 109 hooks to 19 | v with two long bare legs |
| UL: some leaf ℓ of T can sit on slot 0 with every other leaf last on one line, buildable (no spares asked) | **Fails** at 15; all 1,301 trees on 13 dots and all smaller ones (6 to 12) pass | X(6), §8 |
| **UL, rest only graceful** | **Observation**: all trees on 6 to 13 dots (implied by the row above), and X(6) | – |
| one spare instead of two, rest only graceful, one line per leaf | **Fails** at 12, then for every even b ≥ 8 | F(1; 1, 6) |
| U_g: one line serves every leaf up to symmetry, rest graceful | **Observation** to 15 (it follows from U there, [`src/laststep`](../laststep/WRITEUP.md)) | – |
| every leaf-bearing dot in a clean set of ≤ 2 leaves | **Fails** at 10 | `(()()((())(())(())))` |
| the same with clean sets of ≤ 3 leaves | **Fails** at 11 | F(2; 1, 4) |
| SS₂: each other leaf-bearing dot has ≥ 2 leaves ⇒ one line with "own" for all | **Fails** at 13 | `(()()((()())(()())(()())))` |
| SS₂ with one spare | **Fails** at 10 | D(2; 2, 2) |
| **SS₃: the same with ≥ 3 leaves** | **Observation**: 3 or 4 leaves per dot, all trees to 18 dots | – |
| SS₃ with buildable lines only | **Fails** at 16; again at 17; none of 269 at 18 | D(5; 3, 3), then D(6; 3, 3) |
| SS₃ with one spare | **Fails** at 14 | D(2; 4, 4), two graceful lines in all |
| SS with 4 or 5 leaves, buildable lines, two spares | **Observation**: all trees to 19 dots | – |

* *Why 3 or 4 is enough for SS₃.* A dot with more leaves is brought down to 3 or 4 by taking off two at a time; a line for the small tree is cloned back up, by singles or pairs. ∎
  So SS₃ for 3 and 4 leaves implies that every tree with two leaves on some dot v and at least 3 on every other leaf-bearing dot is graceful. The bounded-leaves reduction that [`src/pieces`](../pieces/WRITEUP.md) §5 shows impossible for singles exists for pairs.
* Three-leaf sets repair the 10-dot tree but not F(2; 1, 4). Wider last moves are not the cure; more leaves are. For three stars of 5 leaves with one spare, 248 of 582 lines are self-served; for 3 leaves, 9 of 66; for 2 leaves, 0 of 7.

**Killer trees.** For the trees of `src/mine/universal.py` with at most 35 dots, two spares hung on their dot 0, `climbbig` (5 s a tree) found a line serving *every* leaf-bearing dot, rest graceful, for 34 of 46. The other 12 are **undecided**, not failures; most are symmetric trees (Hub2, Tri2),
where the strict per-dot form is known to fail while the form up to symmetry holds. **Random trees:** 10 of 12 at 30 dots (14 s), 0 of 4 at 50 dots (50 s; the best left 2, 3, 6, 10 dots unserved). Every hit was re-checked by `chkuniv.py`. SS₃ does not apply to these trees, since they have dots with one leaf.

## 6. One level up

Two small trees out of nine (legs of 2 to 4 dots, stars of 2 and 3, four branchings) on c instead of two stars, to 14 dots, 45 pairs each with one and two spares (`fam` on all lines). With two spares every pair has a buildable universal line; with one spare only leg + star of 2 fails, which is F(1; 1, 2). So at this size the obstruction
belongs to two unequal *stars*, not to repeated branches. Coarse scan, nothing larger tried.

## 7. What this says about the induction hypothesis

* **Ask for clean sets, not for last leaves.** Being last is lost when something else is added; being clean is not.
* **Ask only that the rest is graceful.** Buildable is what fails at 17 (H(5; 1, 4)) and at 22 (LAST).
* **Two spares, and own pairs.** One spare fails for all even b ≥ 6; singles alone fail by the two-stars lemma.
* **Next.** (a) Referee §1, §2, §4. (b) A step on the *shape* for trees with 3 or 4 leaves per dot: turn a leaf of a star into a star of its own. All 3-or-4 trees with few branch dots are finite lists by §1, so the shape is the only thing left to induct on.
  (c) Trees with one-leaf dots: H(1; a, 1) is the smallest strand that clones do not reach.

## 8. Two bare legs, and choosing another root

The `src/bigpar` worker reported that v with two spares and bare legs of 4 and 15 edges (22 dots) fails LAST(2), with one buildable line, and that legs 5 and 15 (23 dots) have none. `reroot.py` gives the same counts, 1 and 0.

* **The rest-only-graceful form survives on both.** One line with v on slot 0 on which both tips come off *alone* (`legs.py`, found by a constraint solver, re-checked by taking the leaves out). Edges in order, spares first, then each leg from v:
  * legs 4, 15: 0-14 0-19 / 0-21 1-21 1-16 3-16 / 0-17 5-17 5-12 4-12 4-13 9-13 9-15 10-15 10-20 2-20 2-18 7-18 6-7 6-8 8-11
  * legs 5, 15: 0-16 0-21 / 0-22 2-22 2-19 1-19 1-20 / 0-14 9-14 9-13 3-13 3-18 7-18 6-7 6-15 8-15 8-11 5-11 5-17 4-17 4-12 10-12
* **Another root rescues all three trees**, with buildable lines:

| tree | v on the end: lines, universal | a tip of the tree on the end | best other root |
|---|---|---|---|
| legs 4, 15 | 1, 0 | short tip 3, 3; long tip 7, 5 | dot 3 of the short leg: 16, 11 |
| legs 5, 15 | 0, 0 | short tip 3, 3; long tip 7, 7 | dot 4 of the short leg: 13, 11, or dot 14 of the long one: 18, 11 |
| D(5; 1, 11) | 4, 0 | small star's leaf 7, 3; big star's leaf 443, 47 | third stem dot 172, 52 |

(Leaves hanging on the root itself are not asked for, so inner roots next to a leaf are slightly favoured. A tip as root has no such leaves.)

* **UL.** With a leaf ℓ on the end no spares are needed, and ℓ itself always comes off, since its bracket is over everything. *Every tree has a leaf ℓ and a buildable line with ℓ on slot 0 on which every other leaf, up to symmetry, is last:* true for all trees on 6 to 13 dots (1,301 at 13) and on 38 of the 39
  trees tried from the killer set (to 18 dots) with the hooks H(5; 1, 4) and H(5; 1, 8). It **Fails** at 15 on X(6), a path of 7 dots with two legs of 2 on each end: 2 buildable lines, neither universal. (14 dots was not run.) If the rest need only be graceful, 20 of X(6)'s 225 lines do it, so that form stands. With an inner root X(6) also has buildable universal lines, 20 of 28 from a branch dot.
* UL implies that every tree is graceful, so it is a hypothesis about the whole conjecture, not only about trees with two spares. It is an existence statement like the others: no step from T − y to T is claimed.

## 9. How to run

```sh
cd src/f2; mkdir -p out                          # g++ and Python 3
for p in fam clean clone ssb ssc dchk; do g++ -O2 -march=native -pthread -o out/$p $p.cpp; done
g++ -O2 -march=native -pthread -o out/lfam ../laststep/fam.cpp; g++ -O2 -march=native -pthread -o out/climbbig ../laststep/climbbig.cpp
out/clone 10 4                                   # §1
python3 bases.py check; python3 three.py         # §2 (bases.py find makes bases.txt again, 10 s)
python3 triple.py; python3 cover.py star 3 6 22 5
for a in 3 4 5 6 7 8 9 10 11; do python3 names.py hook 2 $a 1 1; done | out/fam     # §2, H(1; a, 1)
out/dchk 2 1 11 5; out/dchk 2 1 5 5 2 1 7 5 2 1 9 5; out/dchk 2 1 15 5; out/dchk 2 1 19 5      # §3 (SHOW=1 prints lines; the last takes minutes)
python3 names.py star 2 1 11 13 5 | cut -d' ' -f2 | out/lfam                       # §3, second program ("orbits" counts the spares, "LASTorbits" does not)
python3 lscan.py 2 star 9 22; python3 lscan.py 3 star 10 22; python3 lscan.py 2 hook 10 20; python3 lscan.py 3 hook 11 19
for i in 0 1 2; do python3 classify.py $i 18; done                                 # §4
for j in 1 2; do out/dchk $(for b in $(seq 5 40); do echo $j 1 $b 1; done); done
for n in 10 11; do for K in 2 3; do python3 allgen.py $n 2 | out/clean $K | grep 'anyK 0'; done; done     # §5
for n in 10 11 12 13; do python3 ssgen.py $n 2 | out/clean 2 | grep 'own2 0'; done; python3 ssgen.py 10 1 | out/clean 2 | grep 'own2 0'
for n in $(seq 9 18); do python3 ssgen.py $n 2 3 4 | out/ssb | grep ' ss 0'; done; out/dchk 2 3 3 5 2 3 3 6 1 4 4 2      # 18 dots takes about 2 min
for n in $(seq 13 19); do python3 ssgen.py $n 2 4 5 | out/ssb | grep ' ss 0'; done
python3 copies.py                                # §6
python3 reroot.py legs415 0 1; python3 reroot.py legs515 0 1; python3 reroot.py D5_1_11 0 1     # §8 (up to a minute each)
pip install ortools; python3 legs.py 2 4 15; python3 legs.py 2 5 15
for n in 6 7 8 9 10 11; do python3 anyroot.py $n; done; python3 anyroot.py 12 leaf; for k in 0 1 2 3; do python3 anyroot.py 13 leaf $k 4; done
python3 killroot.py 18; python3 x6.py
bash big.sh                                      # §5, killer and random trees (3 min; uses the clock, so counts vary a little)
```

Rows saved to the scratch store under `src/f2: …`: the 28 base lines and 9 three-star lines, the four buildable lines of D(5; 1, 11), and the kills.
