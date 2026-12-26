# Every inner node, from 14,000 nodes on (Theorem H-large)

**Theorem.** *Let T be a caterpillar with **n ≥ 14,000** nodes and at most 3 edges at every node. Walk along the path of all nodes that are not leaves and mark its nodes with exactly two neighbours, the two ends of that path aside. Suppose no three marked nodes follow each other directly. Then for every node v and every place t of the side of v there is an α-labelling of T with v on place t, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

**Corollary 1.** *Every node of such a tree can get the number 0 in a graceful labelling.*

**Corollary 2.** *Take two such trees and join any node of one to any node of the other by an edge. The new tree has an α-labelling.*

**Verdict: proof complete, my check passes.** Status: **Proved**, computer-assisted: the finite facts about short pieces and the size part are computed, each by two separate programs, the size part in exact fractions (§8). By hand: stacking (§2), parity (§5), and how the parts fit together (§§6, 7).

*Added by the helm, 25 Dec 2026:* referee A has attacked the parts that were new in this file (Stacking Lemma, parity, Lemma 3 by hand, coverage): holds, with three repairs that do not touch the argument ([report, last section](../../tools/meet/referee/inner4_A.md)): `verify.py` should also test that the two cuts of a row of type 'x' lie on the same side of v (no certificate uses such a row; all pass with the test added, `inner4_A/strict.py`); in §8 the rows for Lemma 2 and Lemma 3 should cite the referee's MINS=7 runs. Ledger row 273.

This settles [Conjecture H](../../src/catpos/HALF.md) for all trees of at least 14,000 nodes. From 16 to 13,999 nodes it stays a **Conjecture** (Theorem U₂ covers part of these trees; §11 lowers the number to 12,500). No novelty claim; no new literature search was made.

![a tree in five pieces, one long piece above and one below the short piece with v](../../figures/inner_lift.png)

*The method: cut the tree into a short piece with v (green) and long pieces, label each alone, and stack the labellings. The long pieces lift v to its place t.*

This is reader B's file: the whole proof in one place, with its own check ([`check_inner/`](check_inner/)). First writer: [`INNER4.md`](../../src/catpos/INNER4.md). Referee A: [`inner4_A.md`](../../tools/meet/referee/inner4_A.md), stands with repairs. What differs from the writer's text, one more false line included, is in §9.

**What it uses:** [Theorem A′-26](aprime26_25dec.md), [Statement N](aprime_24dec.md#8-lead-the-far-end-takes-every-place), [Theorem U₂](surplus2_25dec.md) (all three **Proved**), and the finite facts listed in §8.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w, step | the spine read from one end: 1 = spine node with one leaf ("leafed"), 0 = bare spine node. n = steps + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| 1^k | k leafed steps in a row | 1^3 0 = 1 1 1 0 |
| inner bare step | a letter 0 that is neither the first nor the last letter of w | 1 0 1 has one |
| side, place, depth | the two colour classes are the sides; a *place* is a position on the own side, 0, 1, 2, … from the low end; depth = (size of the side) − 1 − place | on a side of 5 nodes, place 1 has depth 3 |
| R, O | the side of v, and its size; the other side. s̄ is the side that is not s. P_s = number of nodes of the piece P on side s, \|P\| = all its nodes | |
| α-labelling | the places fill both sides, and the sums of the two places along the n − 1 edges are 0, …, n − 2, once each | path a – b – c: a, c on 0, 1 and b on 0: sums 0, 1 |
| inside out | every place replaced by the depth; again an α-labelling | |
| v's step | the spine node that is v, or that carries the leaf v | |
| X̂, Ŷ | all nodes before v's step, all nodes after it | |
| B | the short piece, a stretch of steps with v's step in it. e, f: its first and last step | green in the picture |
| M, N | long pieces, at least 18 nodes on R unless said otherwise. If there is one it is M; if two, M comes first in the word | |
| X, Y | first and last piece | grey and red |
| c; α, β | the place of v inside B; the places of e and f inside B; with a bar (ᾱ, β̄) their depths | |
| μ(m) | the threshold of A′-26: ⌊26m/100⌋ − 3 for m ≥ 39 nodes, 4 for 17 to 38 nodes | μ(100) = 23 |
| extreme | place 0 or depth 0 | |
| free | a piece is free if the parity rule (§4) does not bind it | 1 0 1 1 |
| layout, level | the order in which the pieces are stacked; the number of pieces below a missing sum (§2) | |
| window | the stretch of steps taken as B | |

**From tree to word.** Spell the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1 (one leaf becomes the end of the spine); an inner node gives 1 or 0. The inner bare steps are the marked nodes and 0 0 0 does not occur. Every stretch of w is again such a word.

**Two choices without loss.** Turning inside out sends place t to R − 1 − t, so let **t ≤ (R − 1)/2**. The word may be read from either end.

**Two cases are done at once.** (i) The word has at most one inner bare step, or more generally lies in the class U₂ of [Theorem U₂](surplus2_25dec.md): that theorem, exception included. (ii) v is the first or the last step of w: Statement N. (Its exception 0 1^k has v as the only node with two neighbours; there the even places are exactly right, by the count mod 2.) **So from now on w is not in U₂ and v is not an end of the spine.** In particular the exception does not occur any more.

## 1. What is known about one piece

* **Sizes.** *In a stretch with r nodes on one side and o on the other, o ≤ 2r + 1 and r ≤ 2o + 1*; so each side has at least (m − 1)/3 of its m nodes. (Every edge has one end on each side, a node has at most 3 edges, and there are r + o − 1 edges.)
* **Steps.** One step adds at most 1 node to a given side. So r nodes on a side need at least r steps, and every number of nodes is hit by some cut.
* **A′-26.** *A piece with at least 27 nodes (or 17, where μ = 4) has, for each p ∈ {0, 1} and each place q ≥ μ of the other end, an α-labelling with one end on p and the other on q, unless the parity rule excludes it.* Inside out: one end at depth 0 or 1, the other at depth ≥ μ.
* **N.** *In a piece with at least 18 nodes the last step takes every place, except that in 0 1^k it takes exactly the even ones.* For Y this is used backwards: its first step takes every place, unless Y = 1^j 0; then only the even ones. We say **Y insists**; likewise X = 0 1^j insists.

For m ≥ 27: μ(m) ≤ 0.26 m − 3, and (m − 1)/3 − μ(m) > 2, so each side has at least μ(m) + 3 nodes.

## 2. Stacking

Cut w into k pieces, label each by an α-labelling, and put the pieces on top of each other in some order: every place in a piece is raised by the number of nodes of the same side in the pieces below it. Let N_i be the number of all nodes in the lowest i pieces.

**Stacking Lemma.** *Give the k − 1 cut edges different levels i ∈ {1, …, k − 1}. Suppose that for every cut edge, with ends in the a-th and the b-th piece from below, a < b, the level satisfies a ≤ i < b, and, with s the side of the end in the lower piece,*

> **(depth of the lower end in its piece) + (nodes on s in the pieces a + 1, …, i) = (place of the upper end in its piece) + (nodes on s̄ in the pieces i + 1, …, b − 1).**

*Then the result is an α-labelling of w, and v is on place c + (nodes on R in the pieces below B).*

*Proof.* The places fill both sides. In the j-th piece from below an edge has one end on each side, so its sum grows by N_{j−1}: these sums become N_{j−1}, …, N_j − 2. What is missing up to n − 2 is N_1 − 1, …, N_{k−1} − 1. Let S_j be the number of nodes on s in the lowest j pieces and S̄_j the same for s̄. The cut edge has the sum (S_a − 1 − depth) + (S̄_{b−1} + place). By the assumption, place − depth = (S_i − S_a) − (S̄_{b−1} − S̄_i), so the sum is S_i + S̄_i − 1 = N_i − 1. Different levels give the different missing sums. ∎

(For two pieces this is Kotzig's joining rule, 1973; the lemma is that rule applied repeatedly.)

## 3. The eleven layouts

The last long piece always ends in one of three ways. Let Z be this piece, D the depth asked of its first step (on side q), l the side of its last step, δ the depth given to that last step, and u the number of nodes on l in the pieces between Z and Y in height. In all layouts Z is lower than Y and the edge Z – Y has the highest level, so Y's first step gets the place δ + u.

* **(e)** D ∈ {0, 1}; δ ∈ {μ(Z), μ(Z) + 1}. Asks Z_l ≥ μ(Z) + 3 and Y_l̄ ≥ μ(Z) + 2 + u.
* **(d)** μ(Z) ≤ D ≤ Z_q − 2; δ ∈ {0, 1}. Asks Y_l̄ ≥ 2 + u.
* **(p)** 1 ≤ D ≤ Z_q − 1 − μ(Z); last step on place 0 or 1, that is δ ∈ {Z_l − 1, Z_l − 2}. Asks Y_l̄ ≥ Z_l + u.

In each row the letters q, r, s are explained where they occur: q always belongs to a cut on the left of a piece's first step or to e, r to f, s to the last step of M. "Last" and "first" mean last and first step. The equations are the Stacking Lemma for the order and the levels in columns 3 and 4.

| | word | low to high | levels of the cuts, left to right | v's place t | equations and conditions |
|---|---|---|---|---|---|
| **U** | X B Y | B X Y | 1 2 | c | X's last on place ᾱ. Y's first on place β̄ + X_s, s = side of f |
| **I** | X M B Y | M B X Y | 2 1 3 | M_R + c | α ∈ {0, 1} is the depth of M's last. M's first (side q) at depth D′ ∈ {μ, μ + 1}, M_q ≥ μ + 3; X's last on place D′ + B_q: X_q̄ ≥ μ + 2 + B_q. Y's first on place β̄ + X_r, r = side of f: Y_r̄ ≥ β̄ + X_r + 1 |
| **S** | X B M Y | X M B Y | 1 2 3 | X_R + M_R + c | X's last at depth α + M_q, q = side of e. β ∈ {0, 1} = D; M ends by (e), u = B_l |
| **L0** | X B M Y | M B X Y | 2 1 3 | M_R + c | X's last on place ᾱ. β ∈ {0, 1} = D; M ends by (e), u = B_l + X_l |
| **L1** | X B M Y | M X B Y | 2 1 3 | X_R + M_R + c | X's last at depth α. D = β + X_r, r = side of f; M ends by (d) or (p), u = X_l + B_l |
| **L2** | X B M N Y | N X B M Y | 2 3 1 4 | X_R + N_R + c | X's last at depth α. β̄ ∈ {0, 1} is the place of M's first; M's last (side s) on place P with μ(M) ≤ P ≤ M_s − 2; D = P + X_s + B_s; N ends by (d) or (p), u = X_l + B_l + M_l |
| **L4** | X B M N Y | N M X B Y | 3 2 1 4 | X_R + M_R + N_R + c | X's last at depth α. M's first at depth D₂ = β + X_r, r = side of f. Far: μ(M) ≤ D₂ ≤ M_r̄ − 2, M's last (side s) at depth 0 or 1, D = M_s − 1 or M_s − 2, N ends by (d) or (p). Near: 1 ≤ D₂ ≤ M_r̄ − 1 − μ(M), M's last on place D ∈ {0, 1}, N ends by (e). u = M_l + X_l + B_l |
| **L6** | X B M N Y | N M B X Y | 3 2 1 4 | M_R + N_R + c | X's last on place ᾱ. β ∈ {0, 1} is the depth of M's first; M's last (side s) on place D, 0 ≤ D ≤ M_s − 1 − μ(M); N ends by (d) or, for D ∈ {0, 1}, by (e). u = M_l + B_l + X_l |
| **L7** | X B M N Y | N X M B Y | 2 3 1 4 | X_R + M_R + N_R + c | X's last at depth α + M_q, q = side of e. β ∈ {0, 1} is the depth of M's first; M's last (side s) on place P, 1 ≤ P ≤ M_s − 1 − μ(M); D = P + X_s; N ends by (d) or (p), u = X_l + M_l + B_l |
| **W** | X M B N Y | N X B M Y | 2 3 1 4 | X_R + N_R + c | ᾱ ∈ {0, 1} is the place of M's last; M's first (side q) on place P ∈ {μ, μ + 1}, M_q ≥ μ + 3; X's last at depth P + B_q: X_q̄ ≥ μ + 2 + B_q. D = β + X_r, r = side of f; N ends by (d) or (p), u = X_l + B_l + M_l |
| **R2** | X M B N Y | X N B M Y | 1 3 2 4 | X_R + N_R + c | ᾱ ∈ {0, 1} is the place of M's last; M's first as in W; X's last at depth P + N_q + B_q: X_q̄ ≥ μ + 2 + N_q + B_q. β ∈ {0, 1} = D; N ends by (e), u = B_l + M_l |

Where X is asked for a place or depth k on its side s, this needs X_s ≥ k + 1; k is taken at its worst over the window. If v is the leaf of the first step, U and L0 are read without X.

**Two values at every joint.** Wherever a long piece ends at a place that is not fixed by the neighbour, the table offers *two consecutive* values, and the size conditions ask for both. (In L2, L6, L7 the interval for P or D must contain two consecutive values that also suit the way N ends; L6 with (d) uses D = μ(N), μ(N) + 1.) Parity needs this in §5. Apart from the values 0 and 1, no end of a long piece is ever extreme.

The table is programmed once, in [`table.py`](check_inner/table.py), and used by the check of the size part.

## 4. The parity rule

This is §2 of [A′-26](aprime26_25dec.md#2-the-parity-rule). In a demand (first step on p, last step on q) the known places are those of the two ends; and if an end step has letter 0 and is extreme, its neighbour is extreme on its own side too. All other inner bare steps have an unknown place. *A demand is free, hence never excluded, if some inner bare step has an unknown place. If not, it is excluded exactly if (number of nodes with two neighbours on odd places) + (A − 1)(B − 1) is odd, A and B the sizes of the sides.*

Take a piece of at least 18 steps whose two ends are not both extreme. Read it from one end, the *near* one; the other is the *far* one. **It is not free only in these cases:**

| Piece | What the rule says |
|---|---|
| 1^k | couples: each value of one end allows exactly one parity of the other |
| 1^k 0 | the leafed end must be on an even place (its depth is even too); the bare end is not bound |
| 0 1^k | the same read backwards: the far end must be even, the near end is not bound |
| 0 1^k 0 | nothing is bound |
| 0 0 1^k, first step extreme | the far end has one parity (which one depends on k and on the end at which the first step lies). First step not extreme: free |
| 0 0 1^k 0, first step extreme | nothing is bound |
| 1^k 0 0 and 0 1^k 0 0, last step extreme | the mirror images |

*Proof.* An inner bare step at least two steps away from both ends has an unknown place, and one at position 2 is known only if the first letter is 0 and extreme; likewise at the other end. This gives the list. In 1^k both ends have two neighbours: changing one place by 1 changes the parity. In 1^k 0 only the first step has two neighbours; as the zigzag labelling with that step on place 0 exists, exactly the even places are allowed; turned inside out, the zigzag puts this step on the last place of its side, so that place is even too, and depth and place have the same parity. In 0 1^k 0 no node has two neighbours whose place could vary; the zigzag exists. In 0 0 1^k with the first step extreme, the second step is known and the last step is the only variable one. In 0 0 1^k 0 nothing is variable, and the zigzag exists. ∎

(In the layouts of §3 only M in L6 can have both ends extreme. If it begins with 1, the table holds for it all the same, as an extreme leafed end makes nothing known. If it begins with 0, it is free; see the proof of (P1).)

**Only the word "one parity" is used below, not which one.** (The writer's text says that in 1^k the two *depths* have equal parity. That is false for even k: the rule is δ ≡ D + k − 1 mod 2. See §9.)

## 5. Parity: some choice always works

This section is for the layouts I, S, L1, L2, L4, L6, L7, W, R2 with M and N of at least 18 nodes on R (so at least 18 steps and 27 nodes), and X, Y of at least 18 nodes. U and L0, where X may be short, are left to Lemma 2.

**Lemma 1 (computed).** *Know 18 letters on each side of v's step. For each use in the table there is a window B, with at least one step on each side of v's step, inside the box given there, such that*

*(a) outside B, on each side, the known letters are not all used up, and they are not 0, 0 0, 0 1…1 or 0 0 1…1: if they begin with a 0, a further 0 follows after some 1;*
*(b) if B has an inner bare step other than v, all 16 combinations (c ∈ {7, 8, 9, 10}, parity of α, parity of β) but at most one occur in α-labellings of B; if not, both ends of B are leafed and all combinations occur that the parity rule allows, 8 of 16.*

| Use | asked of B besides | layouts | steps before / after v's step, at most | nodes on R / on O, at most | sides |
|---|---|---|---|---|---|
| A | α ∈ {0, 1} | I | 14 / 14 | 19 / 23 | f on R or on O, as wanted |
| B | β ∈ {0, 1} | S, L6, L7 | 14 / 14 | 19 / 23 | e on R or on O, as wanted |
| D | nothing | L1, L4 | 13 / 13 | 15 / 23 | f on R or on O, as wanted |
| E | β̄ ∈ {0, 1} | L2; read backwards (ᾱ ∈ {0, 1}) W | 17 / 17 | 19 / 29 | L2: e, W: f on R or on O, as wanted |
| F | ᾱ ∈ {0, 1}, β ∈ {0, 1} | R2 | 16 / 16 | 20 / 28 | none |

In (b) "parity rule": both ends leafed, so its value is α + β + (A − 1)(B − 1), plus c if v is a bare spine node. *For each c and each parity of α there is exactly one parity of β, and the other way round.*

Fix the layout and the window. The remaining choices are c, one more cut z in the layouts with two long pieces, and the two values at each joint.

**Choice of z.** In L2, L4, L6, L7 the cut z lies between M and N, in W and R2 between X and M. It is not decided by t. Take three cuts, each two steps from the next, so all of the same kind (after a step on R, say). Use the first one, in some order fixed beforehand, such that, read outward from B,
* (z1) the inner piece M is not 1^k 0 or 1^k 0 0, and
* (z2) in L2, L4, L6, L7: the 18 steps after the cut are not 0 1^17.

*One of the three is good.* If M is 1^k 0 or 1^k 0 0 for one cut, then for a cut further out M has its first bare step at least two steps before its last one, so neither form fits. If 0 1^17 follows a cut, the steps right after the cuts 2 and 4 steps further out lie in that 1^17. So each condition spoils at most one cut. With one step more to reach a cut of the wanted kind this moves the cut by at most 5 steps, so by at most 5 nodes on R; §6 allows 6. The choice does not depend on c.

**Choice of c.** Given z, the number of nodes on R up to one last cut is fixed by t and c: the outer end of M in I, S, L1; the outer end of N in the others. We want that cut on a given side (after a step on R, say, or on O; the sizes decide which). Along the cuts of one kind this number grows by 1 or 2: the two steps passed bring one spine node to R and at most one leaf. So of any two consecutive numbers one is hit, and **among c = 7, 8, 9, 10 at least two are good**. Different good c give different cuts.

**Chains.** Look at the pieces on one side of B, outward: Q₁ (perhaps Q₂) and the end piece. Call a parity of β (or α) *allowed* if the joints on that side can be filled.

> **(P1)** For every good c each side allows at least one parity.

*Proof.* Go inward from the end piece. It accepts both values at its joint, or it insists and accepts exactly one of the two consecutive values. Now take a long piece Q with at least one accepted value at its outer end; we show at least one parity is allowed at its inner end. If Q is free, 1^k, 1^k 0, 0 1^k 0 or 0 0 1^k 0, that is the table of §4. (For 1^k 0 the even value.) If Q = 1^k 0 0 or 0 1^k 0 0 with the accepted value extreme, the same. If Q = 0 0 1^k with an extreme inner end, use the other inner value: there Q is free. Only Q = 0 1^k can refuse both inner values. Q₂ is not 0 1^k by (z2). Q₁ is not 0 1^k either: if it begins with 0, Lemma 1 (a) gives a further bare step after a 1, among the first 17 steps of Q₁. As Q₁ has at least 18 steps this is an inner bare step at position 3, …, 17, and Q₁ is **free**. (It could have a known place only as the last step but one of a piece of 18 steps with a bare extreme last step. Then two neighbouring steps are bare, one of them on O, and 18 steps have at most 17 nodes on R.) ∎

> **(P2)** Suppose there is an inner bare step of w on this side of B, and let b be the one nearest to B. If b is not the last step of the piece whose outer end c decides, both parities are allowed, except perhaps if this side reads, outward, **1^i 0 0 1^j 0**.

*Proof.* An end piece with an inner bare step of w is not 1^j 0 read outward, so it does not insist. This settles the sides that consist of the end piece alone. If Q₁ begins with 0 it is free. Let Q₁ begin with 1.
* *b in Q₁.* It is not the last step of Q₁: by assumption if c decides the end of Q₁, by (z1) if z does. So Q₁ is free, unless Q₁ = 1^k 0 0 with an extreme outer end. By (z1) this is not so if z decides the end. If c does, Q₁ is the last long piece, two outer values 0 and 1 are offered, and with the value 1 it is free. So both parities are allowed if the end piece accepts the value 1. It does unless it insists: exception.
* *Q₁ = 1^k, b in Q₂.* Q₁ couples, so we need both values at the joint Q₁ – Q₂. If b is the first step of Q₂: Q₂ is not 0 1^k. If it is 0 0 1^k with an extreme inner end, its two outer values are not extreme and have different parities, and one of them fits, unless the end piece insists: exception. In all other cases Q₂ is free or not bound. If b is inside Q₂: Q₂ is free, or Q₂ = 1^k 0 0 with an extreme outer end, as before. The last step of Q₂ is excluded by assumption.
* *All long pieces are leafed, b in the end piece.* The end piece has an inner bare step of w that is not its own outer end, so it does not insist. It accepts both values, and 1^k hands both on. ∎

**Lemma P.** *In every layout of this section some good c, parities of α and β, and end values fill all joints.*

*Proof.* Take two good c. **B has an inner bare step other than v.** For each good c, (P1) on both sides gives a triple (c, parity of α, parity of β). Lemma 1 (b) lacks at most one triple, and the two triples differ in c.

**B has none.** Then for each c and each parity of one end, B offers one parity of the other. So it is enough that for some good c *one side of B allows both parities*; (P1) serves the other side. Outside B there is an inner bare step of w, since w is not in U₂.
* *Layout I.* The right side is Y alone. If it has an inner bare step of w, Y does not insist and both parities of β are allowed. If not, take the bare step b nearest to B on the left. For at most one of the two good c it is the last step (outward) of M. For the other, (P2) gives both parities of α; the exception does not arise, because M's outer end is at depth μ or μ + 1.
* *Other layouts, an inner bare step left of B.* In S and L1 to L7 the left side is X alone: as before. In W and R2 the left side is M, X and the cut between them is z, so (P2) applies for every c; M's outer end is not extreme, so there is no exception.
* *Other layouts, inner bare steps right of B only.* Let b be the nearest. For at most one good c it is the last step of the piece whose end c decides, because different good c give different ends and z does not depend on c. For the other, (P2) gives both parities of β, or the right side is 1^i 0 0 1^j 0. In that case the inner bare steps of w are two neighbours, on different sides, and perhaps v. Name E the side with two of them, O the other: then O is never more than one ahead, and w is in U₂. ∎

## 6. Sizes for t ≥ 900

Read the word so that X̂_R ≤ Ŷ_R.

**Claim S.** *For t ≥ 900 and n ≥ 14,000 there is a layout, a window side, a wanted side for the last cut and cuts, such that all size conditions of §3 hold with room for every choice left open in §5, or L0 has room with the window of Lemma 2, for one of the two sides l of its last cut.* (One side is enough: Lemma 2 has a window for each l.)

"Room for every choice" means: all counts of B are at their worst inside the box of its use (table above; for L0: 11 / 18 steps, 15 / 21 nodes), c anywhere in 7, …, 10, z moved outward by 0 to 6 nodes on R, the places of e and f in B anywhere, M and N have at least 18 nodes on R, X and Y at least 13 (X in L0: no condition).

*The certificate.* Suppose the claim fails for some word. Then in every option (layout, sides, way to end, cuts) some condition fails. A search tree goes through which one. At a leaf of the tree there is a list of failed conditions; together with the true inequalities below they contradict each other, shown by explicit rational multipliers ≥ 0 whose combination reads "(terms with coefficients ≤ 0) + (negative number) ≥ 0".

*What is assumed about the word, and nothing else:* R ≥ 2t + 1, n ≥ 14,000 (written as n ≥ ν t with ν = 14,000/(upper end of the range of t); n ≥ 3t always, since O ≥ (R − 1)/2), and "Sizes" (§1) for the stretch between two named cuts. The named cuts are the first ones where the number of nodes on R, counted from v's step, is ⌊i t/N⌋, or t − X̂_R + ⌊i t/N⌋, or t, or t − ⌊κt⌋, or X̂_R − ⌊κt⌋ (Ŷ_R in place of X̂_R in the mirror image), with i, N, κ from finite lists. A cut that moves by d ≥ 0 nodes on R moves by 0 to 2d + 1 nodes on O. If the word ends before a named cut, *only the cut* is defined in the word lengthened by leafed steps; the end of w, R and n stay where they are. Then the end piece beyond that cut comes out with at most 0 nodes on R, and its condition (≥ 13 on R) fails, as it should. "Sizes" is used between two cuts, or a cut and the end of w, only where their order is certain.

*One run for all larger t.* The true conditions are whole numbers, so a failed one is ≤ −1. Divide by t: a condition is ℓ + m/t with ℓ linear in (sizes)/t and m a number; rounding of the cuts is put into m at its worst, in a true inequality at its best. If it fails, ℓ + min(m + 1, 0)/T ≤ 0 for every T ≤ t. A true inequality ℓ + m/t ≥ 0 gives ℓ + max(m, 0)/T ≥ 0. Only these two forms are used, so a tree made at T serves every t ≥ T for which n ≥ ν t. The threshold μ appears with a minus sign only, so the larger 0.26 m − 3 may stand for it (larger from 27 nodes on; shorter M, N already fail to be long).

*Regions.* X̂_R/t in [0, 0.95], cut into slabs; or both X̂_R/t and Ŷ_R/t at least 0.95, cut into rectangles (both below 1 is impossible, as R ≥ 2t + 1). In a slab the options are S, L0, L1, L2, L4, L6, L7, W, in a rectangle I, L0, R2, W and their mirror images.

| t from | up to | leaves, all exact | | t from | up to | leaves, all exact |
|---|---|---|---|---|---|---|
| 880 | 1,000 | 143 | | 2,500 | 2,800 | 10,756 |
| 1,000 | 1,500 | 592 | | 2,800 | 3,100 | 43,424 |
| 1,500 | 2,000 | 5,756 | | 3,100 | 3,400 | 36,301 |
| 2,000 | 2,200 | 10,606 | | 3,400 | 3,700 | 32,838 |
| 2,200 | 2,500 | 10,528 | | 3,700 | 4,000 | 30,968 |
| | | | | 4,000 | no end (n ≥ 3t only) | 28,867 |

[`gen.py`](check_inner/gen.py) finds the trees and multipliers with referee A's search and writes them to files. [`verify.py`](check_inner/verify.py) reads them and **does not search**: it takes the conditions from `table.py`, writes the inequalities itself, proves the order of two cuts before it uses "Sizes" between them, checks that at each node every condition that can fail has a branch, that every leaf is a contradiction in exact fractions, and that the regions cover everything. ∎

**From Claim S to the theorem, t ≥ 900.** *Lemma 1 may be used:* the conditions X_R ≥ 13, Y_R ≥ 13 (M, N: 18) hold with B at its largest in the box, which allows at least 13 nodes on R before and after v's step. So at least 26 nodes on R, hence at least 26 steps, lie on each side of v's step. For the layouts of §5, take the window of Lemma 1 for the use of the layout and the wanted side; Lemma P fills the joints with values for which the sizes have room; A′-26 labels M and N (each value offered there has one end at place or depth 0, 1 and the other beyond μ, or, in (p) and L4 near, L6, L7, the first at depth D ≤ size − 1 − μ, that is on a place ≥ μ), N labels X and Y, and B is found by Lemma 1. The Stacking Lemma puts v on place t. For L0 the next lemma does the same.

## 7. A short piece at the start, and t < 900

**Lemma 2 (computed).** *Let v not be the first step. Left of v's step stand any letters (none, if v is the leaf of the first step). The word to the right is as long as needed.*
* ***t ≥ 28.*** *For each side l there is a window B, at most 11 steps before and 18 after v's step, at most 15 nodes on R and 21 on O, such that in L0 with the cut after M on side l, for at least one good c ∈ {7, 8, 9, 10}, all joints X – B – M – Y can be filled.*
* ***t ≤ 27.*** *There is a window B with at most 34 nodes such that U, or L0 with some c ≤ t and M of at least 17 nodes, at least μ(M) + 3 of them on the side of its last step, has all joints filled.*

*Words of U₂ aside; provided Y has room for the places asked, and at least 18 nodes.*

How the programs read it: X is taken exactly, by complete tables up to 17 nodes and by N above. If its first letters are not known, only places are used that *every* possible X offers. The parity rule is evaluated from its definition, with the parity of all sizes followed where Y insists. For t ≥ 28, M is not known letter by letter; the good c are not known, so it is asked that at least three of the four c work, or, where M could be 1^k 0 for one of them, that all four work for M ≠ 1^k 0, or three work with β = 0 (which 1^k 0 also accepts). As two c are good, one of them works.

**Lemma 3.** *Let t < 900 and let both sides of v be long (at least L(t) nodes, see below). Then, words of U₂ aside, U (for t ≤ 13), I, or one of their mirror images works, in all joints and in the condition on Y.*

*Proof for t ≥ 49, by hand.* In I the only condition that is not automatic for long X̂ and Ŷ is Y_r̄ ≥ β̄ + X_r + 1. Let P = X̂_R − Ŷ_O. For a window, let g_R, g_O be its nodes before v's step and h_R, h_O those after it; each side has at most 14 steps, so g_R + g_O ≤ 28 and h_R + h_O ≤ 28.
* *I with f on R.* X_R = X̂_R − g_R − M_R, M_R = t − c, β̄ ≤ g_R + h_R (B has g_R + h_R + 1 nodes on R), Y_O = Ŷ_O − h_O. So the condition holds if P ≤ t − c − 1 − h_R − h_O, hence **if P ≤ t − 39**.
* *The mirror image with the end step of B on O.* Now Ŷ gives the first piece and M′ is taken from it. The condition is Ŷ_O − h_O − M′_O + β̄ + 1 ≤ X̂_R − g_R with β̄ ≤ g_O + h_O, so it holds if −P ≤ M′_O − 1 − g_R − g_O. M′ has t − c ≥ t − 10 nodes on R, so M′_O ≥ (t − 11)/2. Hence it holds **if −P ≤ (t − 11)/2 − 29**.

Every whole number P falls under one of the two if (t − 39) + (t − 11)/2 − 29 ≥ −1, that is t ≥ 48⅓. Lemma 1 has a window for use A with f on R and one with f on O, M has at least 39 nodes on R, and Lemma P fills the joints. ∎

*For t ≤ 48: computed.* The window has at most 34 nodes, so at most 23 on a side. For every surrounding of v, every parity of the four sizes and every class of unknown letters, one of the two choices of sides leaves no whole number P of the right parity uncovered. M has at least 17 nodes, at least 7 on each side.

**The count for t < 900.** Let m be the largest number of nodes M can have: M_R ≤ t − c, so m = 3(t − 7) + 1 for t ≥ 28 in Lemma 2 and for t ≥ 49 in Lemma 3, and 3t + 1 otherwise. Put

> L(t) = 33 + m + 3(μ(m) + 25) + 1.

* *Both X̂ and Ŷ have at least L(t) nodes.* B has at most 33 nodes on one side of v's step and at most 23 on O or R, so in I at least 3(μ(m) + 25) + 1 nodes are left for X, at least μ(m) + 25 on each side, and X_q̄ ≥ μ + 2 + B_q holds; the same in the mirror image. In U, X takes every place asked by B. Lemma 3 applies. (Y has at least 18 nodes, as it keeps all of Ŷ but at most 33. Lemma 1 has its 18 letters.)
* *One of them, say X̂, has a ≤ L(t) − 1 nodes.* Lemma 2 applies if Y has room.
  *t ≥ 28.* L0 needs Y_l̄ ≥ μ(M) + 2 + B_l + X_l, and l may be chosen. Suppose both l fail. Let Y* be the word after the *later* of the two cuts; it lies in both Y. Then Y*_O ≤ μ(m) + 1 + (B + X)_R and Y*_R ≤ μ(m) + 1 + (B + X)_O. The two windows B may differ, but each X with its B is a stretch from the start of w, with at most a + 36 nodes, and the longer one contains the shorter. So |Y*| ≤ 2μ(m) + 2 + a + 36 and n ≤ a + (m + 36) + |Y*|. *Y also has at least 18 nodes:* for n ≥ 13,866, |Y| ≥ n − a − 36 − m > 6,000.
  *t ≤ 27.* The side is given; |Y| ≥ 3(μ(m) + 2 + 23 + X_l) + 1 is enough, with X_l ≤ (2a + 1)/3.

[`bounds.py`](check_inner/bounds.py) adds up: the worst case is t = 899 with m = 2,677, μ = 693, L = 4,865, and **n ≥ 13,866 is enough** (t ≤ 48: 980; t ≤ 799: 12,342). Together with §6 every t is covered for n ≥ 14,000. ∎

**The corollaries.** Turn an α-labelling into numbers: one side gets 0, 1, … by place, the other n − 1, n − 2, … by place; an edge with sum s has length n − 1 − s. Place 0 of the side of v is the number 0 (choose that side as the first). Corollary 2: put both chosen nodes on place 0, one tree inside out, and join.

## 8. Every computed fact, and who computed it

"Own" programs are in [`check_inner/`](check_inner/); they share no code with the writer's ([`inner4/`](../../src/catpos/inner4/)) or referee A's ([`inner4_A/`](../../tools/meet/referee/inner4_A/)), except that `gen.py` imports referee A's search (not trusted, see §6).

| Fact | Program 1 | Program 2 | Not counted |
|---|---|---|---|
| Lemma 1, uses A, B, D, E, F, inside the boxes of §5 | own [`lemma1.cpp`](check_inner/lemma1.cpp): 0 open at 18 letters (A, B, D at 14, F at 17); B up to 46 nodes | referee A, `lemma1A.cpp`: the same numbers of letters | the writer's `lemma1.cpp` also closes at 18 letters |
| Lemma 2, t ≥ 28, box 11 / 18 steps, 15 / 21 nodes | own [`lemma2.cpp`](check_inner/lemma2.cpp): 0 open at 21 letters; B up to 33 nodes | referee A, `lem2_A.cpp`: 0 open at 18 letters | writer's: false parity line (§9) |
| Lemma 2, each t = 0 to 16 | own `lemma2.cpp`: 0 open; t = 0 to 13 at 5 to 27 letters, t = 14 at 29, t = 15 at 31 (left side not lengthened beyond 6 letters), t = 16 by the list below; B up to 34 nodes | referee A, `lem2_A.cpp`: 0 open at 14 letters, B up to 26 nodes (rerun by me) | writer's: the same |
| Lemma 2, each t = 17 to 27 | own `lemma2.cpp`, three lists of c for all long M at once (below): 0 open at 11 to 21 letters | referee A, `lem2_A.cpp`, as before | writer's: the same |
| Lemma 3, each t = 0 to 48 | own [`lemma3.cpp`](check_inner/lemma3.cpp): 0 open within 10 letters (U up to t = 13) | referee A, `lem3_A.cpp`: 0 open within 9 letters; for t = 13 to 48 with I alone (rerun by me, t = 13 to 60) | the writer's `lemma3.cpp`, run by me t by t: 0 open within 10 letters |
| Claim S, eleven ranges of t | certificates checked by own `verify.py`, conditions from own `table.py`, exact fractions | referee A, `cert.py`, conditions of its own, exact fractions | the writer's `sizes.py`, floating point |
| The count for t < 900 | by hand above, added up by own `bounds.py` | referee A, `sizes_small.py`: 13,866 with the same \|M\| | |
| A′-26, N, U₂ | see their files; the base of N has one program | | |

*Lemma 2 for t = 17 to 27, how my program reads it.* It proves for C = 2, …, 7: some window B of at most 34 nodes works for at least three of c = C, …, C + 3 (or the variant for 1^k 0 above), for **every** M with at least 12 steps. Take C = t − 17 for t = 19 to 24, C = 7 for t = 25 to 27: then M has at least 14 or 15 nodes on R, so at least 7 on O and 21 in all, and both sides l are possible. For t = 17, 18 take C = 2: M has at least 12 nodes on R, at least 6 on O, so 18 in all, and the side l = R is used (M_R ≥ μ(M) + 3: by §1 from 27 nodes on, and below that μ = 4 and M_R ≥ 12). For t = 16 take C = 2 as well, now with M of at least 11 steps: M has at least 11 nodes on R and so 17 in all, except M = 0 1 0 1 0 1 0 1 0 1 0 for c = 5; if the right side can begin like that, c = 2, 3, 4 are all asked to work. The variants C = 0 and C = 1 do not close (91,745 open at 26 letters for C = 1); they are not needed.

**Own tests of the text as printed** (tests, not parts of the proof):

| Test | Result |
|---|---|
| The text followed literally ([`follow.cpp`](check_inner/follow.cpp): windows of Lemmas 1 to 3 in their boxes, c = 7 to 10, the cuts of §6, three cuts for z, the end values of §3, nothing else) on words of my own ([`words.py`](check_inner/words.py): one side starved, switches, nearly all leafed with bare steps near the critical cuts, periodic; v near an end; t near R/2, near X̂_R, near 899, small), 14,000 to 40,000 nodes | 928 pairs (v, t) outside U₂, **0 left over** |
| The same with **all pieces labelled, stacked and the whole tree tested from the definition**, 14,006 to 16,952 nodes | 220 pairs, 0 left over, 212 labellings built and right; for 8 my builder of long pieces gave up (it is not exhaustive) |
| The same at 38,687 to 39,842 nodes, the largest built | 12 pairs, 10 labellings built and right, 2 not built |
| Each layout forced, 14,056 to 14,930 nodes, whole tree tested from the definition | built and right: S 5, L1 11, L2 13, L4 13, L6 15, L7 13, W 20, R2 10; I, L0 and U in the rows above |
| Smaller sizes, where the theorem promises nothing | 306 to 992 nodes: 7 of 620 left over; 1,039 to 2,967: 1 of 648; 3,008 to 13,661: 0 of 692 |
| (P1), (P2), the rule for z and the exception as printed, against the parity rule from its definition ([`parity_text.py`](check_inner/parity_text.py)) | 634,000 right sides, 0 wrong |
| Conditions of `table.py` against the equations of the Stacking Lemma, random sizes ([`test_table.py`](check_inner/test_table.py)) | 697,000 cases where the conditions hold, every joint solvable |
| Spoiled certificates ([`tamper.py`](check_inner/tamper.py)): a branch, a failed condition or a hypothesis dropped, cuts swapped, T, n or a multiplier made smaller, a multiplier made negative, 50 times each | all refused where the change breaks the argument; 15 of 400 accepted where the leaf had slack |

## 9. What was changed

1. **A false line, not noted before.** INNER4 §3 says that in 1^k the two depths have equal parity, and that in 0 0 1^k with an extreme first step the far end is even. The first is true for odd k only, the second only for even k. The argument needs only "one parity", so nothing falls. But the writer's `lemma2.cpp` evaluates the false form, so **it is not counted as a program for Lemma 2**.
2. (P2) is stated for the bare step nearest to B, with its exception (referee A), and is now proved by hand. In INNER4 and in the referee's report the check of (P1) and (P2) was partly by program.
3. The cut z is chosen before c, by a rule that does not look at c. Otherwise "at most one of the two good c" is not justified in L2, W and R2, where the last cut depends on z too.
4. The Stacking Lemma replaces the reasoning layout by layout; the table shows the levels and names the sides in L2, L4, L6, L7 correctly (referee A's item 5).
5. Lemma 3 is proved by hand for t ≥ 49. The writer's claim "for all t ≥ 13 at once" was wrong as run (referee A's item 2). No program is needed beyond t = 48.
6. The count for a short side uses the later cut (referee A's item 3).
7. The size certificate is written to files and verified in exact fractions by a program that does not search.
8. Lemma 3 allows U up to t = 13, not 12: my program did not close t = 13 with I alone.

## 10. What was not checked

* A′-26, Statement N and Theorem U₂ are taken as **Proved** from their files. The base of Statement N (18 to 94 nodes) has one program.
* The certificates were *found* by referee A's search. My check does not trust it, but there is no second search; referee A's own check used conditions derived separately.
* Referee A's `lemma1A.cpp`, `lem2_A.cpp` and `lem3_A.cpp` were rerun by me and close as reported (Lemma 3 for t = 0 to 12 with other parameters, also closed); I did not audit their code. They share one set of tables of short pieces, mine another.
* The tests on words of 14,000 nodes and more are samples. No labelling above 39,842 nodes was built. For 10 of 232 pairs in the building tests my builder of long pieces gave up; there only joints, sizes and parity were checked.
* A subagent that had not seen the sources read the hand parts cold. It found no false step, three small gaps and nine unclear places; all are repaired above. Its list of what it took on trust: the computed lemmas, the certificate, the three cited theorems.

## 11. Own lead: 12,500 nodes

**The same proof gives n ≥ 12,500.** The size part closes for t from 800 to 4,000 at n ≥ 12,500: 18 ranges, 327,000 leaves, every one accepted by `verify.py` in exact fractions (split points 800, 850, 900, 1,100, then every 200 up to 3,700, 3,850, 4,000). For t ≥ 4,000 no condition on n is used, and for t < 800 the count of §7 asks 12,342. Referee A had closed the same ranges with conditions of its own. I leave the theorem at 14,000, the number that was refereed as a whole. To go much lower, the count of §7 (about 15.4 nodes for each unit of t) has to be improved, not the certificate.

## Commands

```sh
cd notes/proofs/check_inner; pip install numpy scipy highspy python-flint gmpy2
sh run.sh /tmp/inner          # everything in section 8 that is mine; LONG=1 adds Lemma 2 for t = 13 to 15 (40 minutes)
```

No table is in the scratch store: the certificates (4.5 MB) are rebuilt by `sh certs.sh DIR` in about 5 minutes; piece tables rebuild in seconds.
