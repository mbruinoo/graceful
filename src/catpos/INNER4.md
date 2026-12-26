# Every inner node at slope 0.26: the complete large-n argument, from 14,000 nodes on

**Found (25 Dec 2026).** The direct cut of [INNER3.md](INNER3.md) can be carried through with every bounded term written out. The result would settle [Conjecture H](HALF.md) with an explicit number:

> **Claim.** *Let T be a caterpillar with **n ≥ 14,000** nodes, at most 3 edges at every node, and no three marked nodes in a row (marked: the nodes with exactly two neighbours on the path of all non-leaves, its two ends aside). Then every node of T takes every place of its side in α-labellings; only if T has a single node with exactly two neighbours, that node takes exactly the even places.*

Status: **Conjecture**. The argument below is complete and computer-assisted; no referee has read it, and its finite parts have one program each. It uses [Theorem A′-26](../../notes/proofs/aprime26_25dec.md) (**Proved**), [Statement N](../../notes/proofs/aprime_24dec.md) (**Proved**, §8 there) and [Theorem U₂](../../notes/proofs/surplus2_25dec.md) (**Proved**), and nothing else.

**What is new against INNER3:** one more way of stacking the pieces (W below). It removes the place where the old layouts have no room at all, the first piece having exactly t nodes. No novelty claim against the literature; no new search was made.

![a tree in five pieces, one long piece above and one below the short piece with v](../../figures/inner_lift.png)

*Layout W on a small tree, tested from the definition ([script](../figs/inner_lift.py)).*

| Part | Status |
|---|---|
| The claim above | **Conjecture** (complete argument, unrefereed) |
| The eleven layouts give real labellings exactly when the printed joints hold (§2) | argued in §2; also tested on 960,000 random stacks, 0 disagreements |
| The size conditions as programmed ([`conds.py`](inner4/conds.py)) are enough for the joints of §2 | **Observation**: about 200,000 random cases where the conditions hold, every joint solvable ([`test_conds.py`](inner4/test_conds.py)) |
| The inequalities the certificate of §5 assumes are true of real words | **Observation**: about 830,000 inequalities on 1,300 random words, 0 false ([`test_sizes.py`](inner4/test_sizes.py)) |
| Lemma 1 (short piece round v, both sides long), Lemma 2 (v near an end, or t small), Lemma 3 (t small, both sides long) | closed, all surroundings, one program each (§4) |
| Sizes: some layout has room for every t ≥ 900 once n ≥ 14,000 (§5) | closed: a finite search tree, each leaf a linear program in floating point, bounded again from its dual solution; not redone in exact arithmetic |
| The printed conditions, followed literally by a program, reach every pair (node, place) outside Theorem U₂ | **Observation**, sampled: about 95,000 pairs at 143 to 16,886 nodes, 0 left; 46 left of 40,000 at 83 to 131 nodes (§7) |

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, step | the spine read from one end; 1 = spine node with a leaf, 0 = bare spine node | 1 0 1: three spine nodes, leaves on the outer two |
| side, place, depth | the two colour classes; place = number of nodes of the same side below; depth = number above | lowest node of a side: place 0 |
| R, O | the side of v and its size; the other side. P_s = nodes of piece P on side s, \|P\| = all its nodes | |
| t | the place wanted for v; t ≤ (R − 1)/2, otherwise turn the labelling inside out | |
| X̂, Ŷ | all nodes before, after v's step (v's step with its leaf belongs to neither) | |
| X, Y, B, M, X′ | first piece, last piece, short piece with v, long pieces (M₁, M₂, M₃), first piece when a long piece stands between it and B | the picture: grey, green, red, blue and brown |
| e, f | first and last step of B | |
| α, c, β | places of e, v, f inside B; with a bar: depths | |
| μ | the threshold of A′-26: 4 for 17 to 38 nodes, ⌊26m/100⌋ − 3 for a piece with m ≥ 39 nodes | μ of 100 nodes: 23 |
| free, picks, insists | free: the parity rule does not bind the piece. Picks: it allows one parity at that end. Insists: Y = 1…1 0, whose first step takes only even places | |
| layout, joint | the order in which the pieces are stacked; the edge between two neighbouring pieces | |
| surroundings, window | the letters next to v on both sides; the stretch taken as B | |

## 1. What is used

* **Joining rule** (Classical: Kotzig 1973). Pieces x, y next to each other in the word, x stacked below y: the result is an α-labelling if and only if (depth of the last step of x) = (place of the first step of y). For several pieces apply it repeatedly. In the stacks of §2 every joint reads: *(depth of the cut node in its piece) + (nodes of its side in the pieces above it that are already joined to it)* = *(place of the other cut node in its piece) + (the same for the pieces below it)*.
* **A′-26.** A piece with at least 27 nodes (17 are enough while the threshold is 4) takes one end on place 0 or 1 and the other end on any place ≥ μ, unless its parity rule forbids it. Also inside out (depths for places) and read backwards.
* **N.** A first piece X with at least 18 nodes: its last step takes every place, except that X = 0 1^k takes only the even ones. The same for Y read backwards. Shorter X: complete tables.
* **Sizes.** In any stretch with r nodes on one side and o on the other, o ≤ 2r + 1 and r ≤ 2o + 1.
* **Steps.** Going one step along the word adds 0 or 1 to the number of nodes on a given side, or 1 for a step on that side. So every count is hit by a cut, and r nodes on a side need at least r steps.

## 2. The eleven layouts

Every long piece has at least 18 nodes on side R (so at least 27 nodes) in §5, at least 17 nodes in Lemmas 2 and 3. x, y, m, b with an index are numbers of nodes on that side; s̄ is the other side of s. For the last long piece M its last step is on side l, and Y starts on l̄. s = side of e, r = side of f.

**The two ways to end.** Every layout but U and I ends with a last long piece M that lies lowest or has everything else before Y above it. Let D = demanded depth of its first step (on side q), and u = nodes on side l of all pieces between M and Y in height. Then one of

* **(e)** D ∈ {0, 1}; last step at depth δ ∈ {μ(M), μ(M) + 1}, needs μ(M) + 1 ≤ m_l − 2; Y: μ(M) + 1 + u ≤ y_l̄ − 1.
* **(d)** μ(M) ≤ D ≤ m_q − 2; last step at depth 0 or 1; Y: 1 + u ≤ y_l̄ − 1.
* **(p)** 1 ≤ D ≤ m_q − 1 − μ(M); last step on place 0 or 1; Y: m_l − 1 + u ≤ y_l̄ − 1.

| | word order | low to high | v's place t | joints and conditions |
|---|---|---|---|---|
| **U** | X B Y | B < X < Y | c | X takes place ᾱ; Y takes β̄ + x_r ≤ y_r̄ − 1 |
| **I** | X′ M B Y | M < B < X′ < Y | m_R + c | α ∈ {0,1} = depth of M's last step; M's first step (side q) at depth μ or μ + 1 ≤ m_q − 2; X′: μ + 1 + b_q ≤ x′_q̄ − 1; Y: β̄ + x′_r ≤ y_r̄ − 1 |
| **S** | X B M Y | X < M < B < Y | x_R + m_R + c | X: m_s + α ≤ x_s̄ − 1; β ∈ {0,1}; M ends by (e), u = b_l |
| **L0** | X B M Y | M < B < X < Y | m_R + c | X takes place ᾱ; β ∈ {0,1}; M ends by (e), u = b_l + x_l |
| **L1** | X B M Y | M < X < B < Y | x_R + m_R + c | X: α ≤ x_s̄ − 1; D = β + x_r; M ends by (d) or (p), u = x_l + b_l |
| **L2** | X B M₂ M₃ Y | M₃ < X < B < M₂ < Y | x_R + m₃_R + c | X: α ≤ x_s̄ − 1; β̄ ∈ {0,1}; D = x_q + b_q + (place of M₂'s last step, between μ(M₂) and m₂_q − 2); M₃ ends by (d) or (p), u = x_l + b_l + m₂_l |
| **L4** | X B M₂ M₃ Y | M₃ < M₂ < X < B < Y | x_R + m₂_R + m₃_R + c | X: α ≤ x_s̄ − 1; D₂ = β + x_r: either μ(M₂) ≤ D₂ ≤ m₂ − 2 and D = m₂_q − 1 − (0 or 1), or D₂ ≤ m₂ − 1 − μ(M₂) and D ∈ {0,1}; M₃ ends by (d), (p), or in the second case (e); u as in L2 |
| **L6** | X B M₂ M₃ Y | M₃ < M₂ < B < X < Y | m₂_R + m₃_R + c | X takes place ᾱ; β ∈ {0,1}; D between 0 and m₂_q − 1 − μ(M₂); M₃ ends by (d) or (e); u as in L2 |
| **L7** | X B M₂ M₃ Y | M₃ < X < M₂ < B < Y | x_R + m₂_R + m₃_R + c | X: m₂_s + α ≤ x_s̄ − 1; β ∈ {0,1}; D between x_q and x_q + m₂_q − 1 − μ(M₂); M₃ ends by (d) or (p); u as in L2 |
| **W** | X′ M₁ B M₂ Y | M₂ < X′ < B < M₁ < Y | x′_R + m₂_R + c | ᾱ ∈ {0,1} = place of M₁'s last step; M₁'s first step (side q) on place μ or μ + 1 ≤ m₁_q − 2; X′: μ(M₁) + 1 + b_q ≤ x′_q̄ − 1; D = β + x′_r; M₂ ends by (d) or (p), u = x′_l + b_l + m₁_l |
| **R2** | X′ M₁ B M₂ Y | X′ < M₂ < B < M₁ < Y | x′_R + m₂_R + c | ᾱ, β ∈ {0,1}; M₁ as in W; X′: μ(M₁) + 1 + b_q + m₂_q ≤ x′_q̄ − 1; M₂ ends by (e), u = b_l + m₁_l |

Each may also be used on the word read backwards. *Why they are right:* every column "joints" is the joining rule for the stack in column 3. [`layouts.py`](inner4/layouts.py) tests the equations of the table, written once more by hand, against the definition: 960,000 random stacks of eleven kinds, 0 where the joints hold and the labelling is wrong or the other way round.

The third column of conditions is programmed once, in [`conds.py`](inner4/conds.py), and used by the certificate of §5. [`test_conds.py`](inner4/test_conds.py) compares it with the joints: random sizes, every choice of sides, every end value; whenever the conditions of an option hold, all joints can be filled.

**Two values at every joint.** Wherever a long piece ends far out, the table offers two consecutive values. This is what parity needs in §3. The conditions ask that both fit. A far end is kept off the last place of its side (hence m − 2 in the table), except M₂ in L6: there M₂ is not 1^k 0 0 by the choice of the cut (§3, ii), and only that word would be bound there.

## 3. Parity

The parity rule can only forbid something for a piece that is not free. By [§2 of A′-26](../../notes/proofs/aprime26_25dec.md#2-the-parity-rule) such a long piece has no bare inner step, or it is 0 0 1^k (0) with the first step on an extreme place, or its mirror image. For the two ends of such a piece, with places of the outer end near an extreme:

* 1^k: the two depths have equal parity (it *couples* its ends).
* 1^k 0: the leafed end must be at an even depth; the bare end is not bound. Read backwards, 0 1^k.
* 0 1^k 0: nothing is bound.
* 0 0 1^k with the first step on the extreme place itself: the far end must be even. One step further in: free.
* Y insists (even places only) exactly if Y = 1^j 0.

**Freedom of the cuts.** (i) *c.* Among four consecutive values of c, the count at the cut decided by t takes four consecutive values. Along the cuts whose left step is on a wanted side this count grows by 1 or 2, so **at least two of the four c give the wanted side**. (ii) In L2, L4, L6, L7, W and R2 one cut between two long pieces, or between X′ and M₁, is not decided by t. It may be taken at three places z, z + 2, z + 4 (steps) on the wanted side. At most one of them leaves the outer piece as 0 1^k; at most one makes the inner piece 1^k 0 or 1^k 0 0, as these two lie one step apart. **So one of the three avoids both.** This costs at most 5 nodes on R; §5 allows 6.

**Chains.** Look at the pieces to the right of B, in order: long pieces, then Y. Given the parity of β, can the joints be filled? A contradiction needs a piece that fixes its outer parity by itself, that is 0 1^k or 0 0 1^k, followed by coupling pieces 1^k and closed by one that insists. The first piece next to B is neither 0 1^k nor 0 0 1^k: Lemma 1 (a) gives a further bare step among the known letters, fewer than 18, and the piece has at least 18 steps. The next one is not 0 1^k by (ii). If it is 0 0 1^k, use the free value: one value of the joint is then possible, and the piece before does not fix it. Hence:

> **(P1)** For each c with the wanted side, the pieces right of B allow at least one parity of β. The same on the left for α.
> **(P2)** If there is a bare inner step right of B, not at the end of the piece whose cut c decides, then both parities of β are allowed. The same on the left.

*(P2):* the piece containing the bare step is free, or the bare step begins a piece. In both cases nothing is asked back towards B. If it ended a piece it would be the one decided by c, by (ii).

**Putting B in.** Take the two good values of c.
* *B free.* Lemma 1 gives all combinations (c, parity of α, parity of β) but at most one. By (P1) each good c has an allowed combination; one of the two is not the missing one.
* *B not free.* Then both ends of B are leafed and Lemma 1 gives every combination its parity rule allows: for each c and each parity of α one parity of β. If the word has no bare inner step except perhaps v, it belongs to Theorem U₂. Otherwise there is one outside B. For at most one of the two good c it sits at the end of the piece decided by c. For the other c, (P2) gives both parities on that side, (P1) one on the other side, and B has a combination for it.

In L0 and U the piece X may be short. There Lemma 2 checks the parities one by one, and this section is not used.

## 4. The three finite lemmas

"All surroundings" means: every word without 0 0 0 on a growing number of letters on each side of v's step, v being the spine node of that step or its leaf. A surrounding that is settled is dropped, the others grow by one letter on each side. B is labelled by complete search to 13 nodes and by joins of tables above. "Found" is therefore always a real labelling; "not found" is never used as impossible.

**Lemma 1.** *Let at least 18 letters be known on each side of v's step. For each use below there is a window B such that (a) outside B, on each side, the known letters are not 0 1 1 … 1 and not 0 0 1 … 1; (b) if B is free, all of the 16 combinations (c ∈ {7, 8, 9, 10}, parity of α, parity of β) but at most one occur, and if B is not free, its ends are leafed and all 8 that the parity rule allows occur.*

| Use | asked of B | layouts | sides |
|---|---|---|---|
| A | α ∈ {0,1} | I | f on either side as wanted |
| B | β ∈ {0,1} | S, L6, L7 | e on either side as wanted |
| D | nothing | L1, L4 | f on either side as wanted |
| E | β̄ ∈ {0,1} | L2; read backwards (ᾱ ∈ {0,1}) W | L2: any; W: f on either side as wanted |
| F | ᾱ ∈ {0,1}, β ∈ {0,1} | R2 | some choice of the sides of e and f |

Result ([`lemma1.cpp`](inner4/lemma1.cpp)): **closed at 18 letters**, 0 open. B has at most 46 nodes, at most 29 on a side, and at most 17 steps on each side of v's step.

*Dead end on the way:* asking for F with every choice of the sides does **not** close: 27 surroundings open at 19 letters, 442 at 24. R2 does not need it.

**Lemma 2 (start).** *Left of v's step stand any letters, down to none (v is then the leaf of the first step; the first step itself is Statement N). The word to the right is as long as we like. Then, words of Theorem U₂ aside:*
* *for each t ≤ 27 layout L0 or U works, as far as parity and the pieces X and B are concerned;*
* *for t ≥ 28 there is a window B, at most 18 steps to the right of v's step, with which L0 works for the wanted side l of the last step of M, with some c ∈ {7, …, 10}.*

Here X is taken exactly. If its first letters are not known, only places are used that **every** possible X offers (tables below 18 nodes, N above). M and Y are treated by the list of §3, with the parity of all sizes followed exactly. For t ≥ 28 it is enough that three of the four c work, or that all four work except where M = 1^k 0, which happens for one c at most.
Result ([`lemma2.cpp`](inner4/lemma2.cpp)): **closed** for each t = 0, …, 27 within 14 letters, and for t ≥ 28 within 19 letters. B has at most 29 nodes for t ≤ 27 and at most 33 for t ≥ 28 (21 on a side).

**Lemma 3 (t small, both sides long).** *For every surrounding of v outside Theorem U₂, one of the layouts I, U or their mirror images works: for each t ≤ 12, and with I alone for every t ≥ 13; "long" as in §6.*
*How.* In I the only size condition that is not automatic is β̄ + x′_r ≤ y_r̄ − 1. With P = (nodes of X̂ on the side of f) − (nodes of Ŷ on the other side) it reads P ≤ κ, κ a number read off the surroundings. The mirror image reads P ≥ −κ′. The program checks for one of the two choices of sides that no integer P of the right parity lies strictly between. If the unknown letters are all leafed the parities of X̂, Ŷ are followed exactly.
Result ([`lemma3.cpp`](inner4/lemma3.cpp)): **closed** for t = 0, …, 12 and for all t ≥ 13 at once, within 10 letters; B at most 34 nodes.

## 5. Sizes for t ≥ 900

By symmetry let X̂ have at most as many nodes on R as Ŷ. Write x̂ = X̂_R.

**The question.** Let every condition of the table be written with worst values for all bounded terms: the counts of nodes of B before and after v's step on each side (table below), the places inside B, c ∈ {7, …, 10}, roundings, the shifts of §3 (0 to 6 on R, hence at most 13 on O), the difference of at most 2d + 1 on O when a cut moves by d on R, and μ(m) ≤ 0.26 m − 3. Each condition is then "a linear expression in the sizes ≥ 0". The unknown sizes are: x̂, X̂_O, R, Ŷ_O and the number of nodes on O up to each of finitely many cuts, placed where the number of nodes on R is ⌊i t/N⌋ from v, or t − x̂ + ⌊i t/N⌋, or on the left of v where it is ⌊i t/N⌋ from v (always the first such cut, counted from v). They satisfy the inequality "Sizes" of §1 between any two cuts, R ≥ 2t + 1, and n ≥ ν t.

| layout | Lemma, use | steps of B before / after v's step, at most | nodes of B on R / on O, at most |
|---|---|---|---|
| I, S, L6, L7 | 1, A and B | 14 / 14 | 19 / 23 |
| L1, L4 | 1, D | 13 / 13 | 15 / 23 |
| L2, W | 1, E | 17 / 17 | 19 / 29 |
| R2 | 1, F | 16 / 16 | 20 / 28 |
| L0 | 2, t ≥ 28 | 11 / 18 | 15 / 21 |

(The numbers are the maxima printed by `lemma1` and `lemma2`.)

**The certificate** ([`sizes.py`](inner4/sizes.py)). *Suppose every layout option fails. Then in each option some condition fails.* Search over which one: a node of the search tree is a list of conditions that fail, and a linear program finds the least ρ such that all of them can have value ≤ ρ. The conditions are whole numbers, so a failing one is ≤ −1. Written with that −1 taken over to the left side, a branch with least ρ > 0 is impossible. If all branches are, some option always works. Each program contains only the cuts that its branch names, tied by "Sizes" from each to the next; leaving a hypothesis out can only make a branch harder to close.

*Why one run covers all larger t.* Divide by t. A condition reads ℓ + m/t ≥ 0, ℓ linear in the sizes divided by t and m a number of nodes taken at its worst. If it fails, ℓ + (m + 1)/t ≤ 0, and so ℓ + min(m + 1, 0)/T ≤ 0 for every T ≤ t. A hypothesis ℓ + m/t ≥ 0, m now at its **best**, gives ℓ + max(m, 0)/T ≥ 0. Only these two forms with T enter the program. So one run at T serves every t ≥ T.

*Cases.* x̂ ≤ 0.95 t: slabs of x̂/t of width 1/20, halved (with N doubled) where the tree does not close, down to 1/160; options S, L0, L1, L2, L4, L6, L7, W. x̂ ≥ 0.95 t (then also Ŷ_R): rectangles of (x̂/t, Ŷ_R/t), first cut at 1 and 1.9, then halved where the tree does not close; options I, L0, R2, W and mirror images. In R2 and W the outer piece X′ keeps ⌊κt⌋ nodes on R, κ one of 0.98, 0.96, 0.95, 0.9, 0.8, …, 0.3. L0 asks nothing of X here, so X may be as small as Lemma 2 allows; every other layout asks for 13 nodes of X on R.

| t from | to | n ≥ ν t used, ν = 14,000/(upper end) | linear programs | least closing value (nodes) |
|---|---|---|---|---|
| 900 | 1,000 | 14 | 209 | 3.7 |
| 1,000 | 1,500 | 9.333 | 1,049 | 0.41 |
| 1,500 | 2,000 | 7 | 8,782 | 0.061 |
| 2,000 | 2,200 | 6.363 | 10,106 | 1.2 |
| 2,200 | 2,500 | 5.6 | 24,632 | 0.072 |
| 2,500 | 2,800 | 5 | 54,032 | 0.023 |
| 2,800 | 3,100 | 4.516 | 93,069 | 0.0093 |
| 3,100 | 3,400 | 4.117 | 187,855 | 0.016 |
| 3,400 | 3,700 | 3.783 | 78,135 | 0.0095 |
| 3,700 | 4,000 | 3.5 | 42,098 | 0.015 |
| 4,000 | no end | none | 69,890 | 0.0044 |

All closed. (The number of programs can change a little from run to run: a long case is halved after 8 seconds.) *Rounding:* the bound at each leaf is recomputed from the dual solution. A branch without any solution is not taken on the solver's word either: the same is done for the least amount by which the hypotheses would have to be relaxed (at least 0.5 nodes everywhere). The largest dual error seen is about 10⁻¹⁴ in units of t, against a closing threshold of 10⁻⁶. The closing values in the table are small because the search stops at a branch as soon as its value is positive; they are not the room of the best layout.

*The tight spot* is x̂ between 0.10 t and 0.17 t with t near R/2, the corner referee A described. For t ≥ 4,000 no condition on n is needed at all.

## 6. The remaining t, and the number 14,000

Let t < 900. M has at most t nodes on R, so |M| ≤ 3t + 1; B has at most 34 nodes, 23 on a side, 33 before v's step. A piece with 3k + 1 nodes has at least k on each side.

* **Both sides long.** Put L = 33 + (3t + 1) + 3(μ(3t + 1) + 2 + 23) + 1, or 33 + 73 if larger. If X̂ and Ŷ both have at least L nodes, then in I the piece X′ has at least μ(M) + 2 + b nodes on each side and answers M, and likewise in the mirror image. In U, X takes every depth that occurs in B. Lemma 3 applies.
* **One side short, say |X̂| ≤ L − 1.** Lemma 2 applies. For t ≥ 28 L0 may choose the side l. It needs μ(M) + 2 + b_l + x_l ≤ y_l̄. If this fails for both l, adding gives |Y| ≤ |X| + |B| + 2(μ(M) + 2) − 2. For t ≤ 27 the side is given and |Y| ≥ 3(μ(M) + 2 + 23 + x_l) + 1 is enough.

[`bounds.py`](inner4/bounds.py) adds this up: for t < 900, L ≤ 4,901 and **n ≥ 13,965 is enough**. With §5 for t ≥ 900, every t is covered for n ≥ 14,000. ∎ (as far as this page goes)

**The exception.** Theorem U₂ carries the case of a single node with two neighbours; that is the only place where even places alone appear.

## 7. Tests

[`follow.cpp`](inner4/follow.cpp) takes a tree, v and t, and tries exactly the layouts and the end values printed in §2, both ways round, with the parity rule evaluated and B from tables. No other choices are allowed.

| nodes | pairs | left over | of these in words of Theorem U₂ |
|---|---|---|---|
| 83 to 131 | 40,000 | 278; with B up to 34 nodes 265 | 219 |
| 143 to 251 | 40,002 | 3 | 3 |
| 293 to 401 | 40,005 | 1 | 1 |
| 307 to 2,998 | 6,004 | 1 | 1 |
| 898 to 1,101 | 6,006 | 0 | |
| 1,318 to 16,886 (referee A's own families, `words_y.py`) | 168 | 0 | |
| 2,801 to 3,200 | 3,005 | 0 | |
| 13,512 to 14,485 | 406 | 0 | |

In the first row 46 pairs at 90 to 111 nodes, outside Theorem U₂, are not reached by the printed layouts. That is far below the claim.

The words come from families written anew after referee A's description ([`pairs.py`](inner4/pairs.py)): poor first part and rich last part, nearly all leafed, many switches, mixed stretches; t near R/2, small, near |X̂|; v near an end. The program answers "do the printed conditions hold"; it does not build labellings of thousands of nodes. All 11 layouts were built and tested at small sizes (§2). B has at most 20 nodes here, 34 in the last try at the pairs left in the first row.

## 8. The earlier programs

* **The L0 slip** (Y counted with the nodes of X missing) is in [`kappa.py`](inner3/kappa.py) and [`wall.cpp`](inner3/wall.cpp) only. Both are superseded by `sizes.py` and marked so.
* `direct.cpp`, `hand.cpp`, `edge.cpp` of INNER3 were read for the same slip: not there. `direct.cpp` computes every joint from the stacking order. `hand.cpp` uses I, L1, R2 and a form of W without L0, with the right count for Y. `edge.cpp` has no size condition.
* So the numbers κ, K = 80 and 112,000 of INNER3 have no standing; its other limit runs do.

## 9. Expected against actual, dead ends

* *Expected:* the wider L1 would give room everywhere. *Actual:* at |X̂| = t all old layouts have room 0 in the limit; W is needed.
* *Expected:* room about 0.017 t and n₀ of some tens of thousands. *Actual:* 14,000. Using n ≥ ν t for t below 4,000 was the step that brought it from about 60,000.
* The strict form of Lemma 1 for F does not close (§4).
* A first count treated "demand exactly at the far end" as fine and showed room 0.24 at |X̂| = t. That was a slip.
* **Four slips of my own, found on re-reading the size program and corrected before this page was finished.** (1) In I, R2 and W the nodes of B (and of M₂ in R2) were counted on the wrong side; the table of §2 had the same slip, the follower of §7 did not. (2) L1, L2 and L4 compared X with one side of B only, and the wrong one. (3) L6 had no condition on X, though Lemma 1 is used there. (4) The roundings in the hypotheses were taken at their worst instead of their best value. The corrected version did **not** close with the old options when both sides are long: near x̂ = 1.79 t neither I nor R2 with X′ at 0.9 t has room. W, L0 and more places for the cut close it. Since then the conditions stand in one file with a test of their own.
* **Rounding.** With "Sizes" only between neighbouring cuts of the grid, one node is lost at each of some hundred cuts, and t below about 6,000 would need n ≥ 5 t. Tying the named cuts directly removes this and makes the programs small; it is what keeps the number at 14,000 after the corrections.
* A search with a coarse grid (cuts at t/20) fails for small and middle x̂/t; the grid has to go to t/160 in places. That is the grid, not the mathematics.

## 10. What is not done

1. No referee. Lemmas 1 to 3 have one program each and share their tables (`pieces.h`). Referee A's programs closed nearby forms of Lemmas 1 and 3.
2. The leaves of §5 are floating-point linear programs, not exact ones.
3. Statement N has one program for its base.
4. **From 14,000 down to 16 nodes** the statement stays open. The samples at 150 to 3,000 nodes left nothing; neither this method nor more computing of whole trees reaches that. The follower still leaves 46 of 40,000 sampled pairs at 90 to 111 nodes, so its layouts are not enough there. §6 alone needs 13,965.
5. Slopes 0.24 or 0.22 for A′ were not tried.

## Commands

```sh
pip install scipy matplotlib
sh src/catpos/inner4/run.sh /tmp/inner4        # everything on this page but the certificate for t >= 2,500; about 8 minutes on 4 processors
LAST=1 sh src/catpos/inner4/chain.sh 14000 /tmp/inner4/n14 900 1000 1500 2000 2200 2500 2800 3100 3400 3700 4000     # the table of section 5; about 20 minutes
python3 src/figs/inner_lift.py                 # the picture
```

No tables were kept: the piece tables rebuild in a few seconds.
