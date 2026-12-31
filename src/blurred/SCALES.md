# Scale by scale: a plan without fronts and without tables (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_scale_by_scale.md) · programs [`scales_law.py`](scales_law.py), [`scales_corner.py`](scales_corner.py), [`scales_paths.py`](scales_paths.py) ([output](scales.out)), [`scales.py`](../figs/scales.py) (picture)

*Read by referee A ([report](../../tools/meet/referee/scales_A.md)): Proposition 1, the zigzag start and the rigidity stand; Lemma 2 and the seven-edge start needed small repairs, made below and marked (A). §4 was not looked at.*

## 0. What was found

**The question "is there a law that takes the state at scale s to the same state at the next scale?" has the answer yes, for every share of leaves and with no table** (Proposition 1, by hand). The change that makes it possible: do not cut the tree into many small pieces. Take the nodes in an order in which every beginning is almost connected (Lemma 2, by hand). Then very few edges are left open at any time, the numbers and the places keep pace, and the leaves only have to correct a second-order effect.

So stars, forks, the tripling block, the taper and Lemma M are not needed behind the start. This points at a cleaner first target:

> **Target A (not proved).** *For all Δ and C there is n₀: every tree on n ≥ n₀ nodes in which no node has more than Δ neighbours and no bare path has more than C nodes is graceful.*

Such a tree has at least n/(2C+2) leaves automatically. It contains, for example, all trees without nodes of degree 2 and with bounded degree.

**What is missing for Target A** (§5): the exact law at the corner right behind the start (a linear program says there is room, §4), and the *stage lemma*: one stage can be carried out exactly, without its errors growing from stage to stage. For trees with long bare paths the start itself is also missing (§3).

![a graceful tree of 60 nodes built from a path outwards, and its linear diagram](../../figures/scales.png)

*A real tree. Blue: the start, a path whose later nodes have side branches. Then the tree is added part by part; each colour has a full range of lengths, the longest first. (This one was found by a random search; it shows the order, not the law.)*

### 0.1 Words

| handle | plain meaning | example in the picture |
|---|---|---|
| low x, high y, place | the number x; the number N−y; N − length. Low x to high y has place x+y | N = 59: 5–55 is low 5, high 4, place 9 |
| scale s | the moment when all places below s are done; then almost all numbers up to s/2 from either end are used | |
| open edge | an edge from a node that has a number to one that has none yet | after blue: 4–51 |
| inner node, waiting leaf | a node placed by the random law; a leaf placed afterwards | |
| offset | half of (y−x)/(x+y) for an edge low x–high y: how far it is from symmetric | 5–55: −1/18 |

## 1. The order

**Lemma 2** (unrefereed)**.** *For all Δ, δ there is C′: let T be a tree on n nodes, degrees ≤ Δ, at least δn leaves, and P a path of m nodes in it, m ≤ δn/4. For m large enough the nodes can be ordered, those of P first, so that for all s ≥ C′m*
* *(a) at most C′(√s+m) edges join the first s nodes to the others;*
* *(b) among any s^(3/4) consecutive nodes that end at position s, the share of leaves is at least δ/2.*

*Proof.* Delete P; at most Δm components remain. Work from the outside in: S₀ is everything but P, and S_k has half the size of S_{k−1}, down to size about C′m. Cut each component of T[S_k] into connected pieces of at most Δ√|S_k| nodes, all but one per component with at least √|S_k| nodes. Give each piece the vector (its nodes, its leaves, its edges out of S_k), divided by Δ²√|S_k|. By Steinitz's lemma the pieces can be ordered so that each beginning has, in each coordinate, its fair share up to a constant number of units (each coordinate scaled by its own largest value), that is up to O(√|S_k|). S_{k+1} is the first half, corrected inside one piece.
*Number of pieces* (A). p_k ≤ √|S_k|+q_k, q_k the number of components of T[S_k]. Put the number of pieces of the level before into the vector too: then q_{k+1} ≤ ½p_k+O(√|S_k|). As ½ < 1/√2 and p₀ ≤ √n+Δm: p_k ≤ C(√|S_k|+Δm·2^(−k)).
*Edges out* (A). The edges between pieces form a forest on the pieces, and the piece that is cut adds at most Δ²√|S_k|. So b_{k+1} ≤ ½b_k+p_k+O(√|S_k|), hence b_k ≤ C(√|S_k|+Δm(k+1)2^(−k)). For |S_{k+1}| < s ≤ |S_k| the open edges are at most (those at P)+b_k+p_k+Δ²√|S_k| ≤ C′(√s+m). For s ≥ m² this is O(√s); before that see §4.
*Leaves.* The share in S_{k+1} differs from that in S_k by O(|S_k|^(−1/2)); these add up to O(m^(−1/2)). A window of s^(3/4) nodes has the share up to O(s^(1/2−3/4)). ∎

*Why this matters.* In [`ALMOST_ALL`](../../notes/proofs/almost_all_B_31dec.md) and [`LEAFY.md`](LEAFY.md) the front had 4.5U open edges at scale U. That is what forced a leaf share of 1/3, then the extra stars, then the taper. Here it is √U.

## 2. The law that repeats itself

Let ε < 1/10, λ a leaf share. At **every** place z put one edge:
* with probability 1−λ an edge between inner nodes, with ends z(½−ξ), z(½+ξ), the offset ξ even on [−ε, ε];
* with probability λ a leaf edge, parent on z(½−ζ), leaf on z(½+ζ), ζ = h+ξ; either side is the parent's with probability ½.

**Proposition 1** (unrefereed)**.** *If λ is given and ε² ≤ λ/100, there is h = O(ε²/λ), 0 ≤ h ≤ ¼, such that at every distance t from either end the numbers are used exactly once: a constant share c by inner nodes, 1−c by leaves; each inner node has 2 edges to inner nodes and r waiting leaves on average, c and r constant.*

*Proof.* If z runs with density 1, the point z·u has density 1/u. So on one side the ends of inner edges have density (1−λ)·E[1/(½+ξ)] = 2(1−λ)μ, μ = E[1/(1+2ξ)] = 1+O(ε²), μ ≥ 1; so c = (1−λ)μ. Leaves have density λE[1/(1+2ζ)], their parents λE[1/(1−2ζ)] = rc. It remains to have

> (1−λ)μ+λ·E[1/(1+2h+2ξ)] = 1.

At h = 0 the left side is μ ≥ 1. At h = ¼ it is at most (1−λ)(1+5ε²)+0.7λ < 1. It is continuous and falls in h. The derivative in h at small h is about −2λ, so h = O(ε²/λ). r is then given; it is within O(h) of λ/(1−λ). ∎

*(μ ≤ 1+5ε² for ε ≤ 1/10; ε² ≤ λ/100 is generous.)* Tried for nine pairs λ, ε, three of them in this range: eight have an h, and there direct sums over 40,000 places give the shares of the proof; λ = 0.03 with ε = 0.1 has none. (For λ = ε = 0.1 the last number printed, 0.1275 against 0.1317, is low because the sum stops at a last place.) *The tree fixes r, not λ:* r depends continuously on λ and is λ/(1−λ) up to a factor 1+O(ε²/λ), so for small ε the wanted r is hit by some λ (A).

**What the state is.** At scale s: all places below s are used, none above except by open edges that were fixed in advance; numbers at distance t from an end are used with a share that depends on t/s only, 1 below (½−O(ε))s and 0 above (½+O(ε+h))s. To the state belong also the parents that still wait for a leaf, a known function of t/s (A). That is the whole state. The law of the next stage [s, (1+κ)s) is the same picture enlarged.

**In the middle of the line** the width stops growing: from some place ε′N on, offsets z·ξ are replaced by offsets of constant width ε″N. For a constant width the numbers come out right with h = 0, and x, N−y may cross the middle (each length ℓ has its pairs {x, x+ℓ} with x+(x+ℓ)−N of the given law). The last stage then uses real lengths |x−y|, as in [the finish](../../notes/proofs/switches_B_31dec.md). The change from growing to constant width needs h between the two values; it was not written out.

## 3. The start

**With side branches: a zigzag.** *In a tree as in Target A, every path has among any C+1 consecutive nodes one with 3 or more neighbours; and there are paths of m nodes for any m, if n is large* (at least log n/log Δ). Number such a path 0, N, 1, N−1, …: the places 0, …, m−2 are used once, and the numbers below m/2 at both ends. Behind the corner there are then many old nodes with an open edge: a share of at least 1/(C+1) of the path. ∎

**Long bare paths are rigid.** *Let all numbers below T be used at both ends and all places below 2T−1, and let the only open edge be at low T−1. Then the next place is forced: 2T−1 = low T−1 + high T.* (An edge between two new numbers has a place ≥ 2T.) *As long as the nodes placed have only one further edge, this repeats:* the next place 2T is low T + high T, and so on. **So a bare zigzag that starts at an end never widens,** however long. It needs side branches, or several paths from place 0 on.

Several paths can: seven edges on the numbers 0, 1, 2 lead into three zigzags at the same time, which together have all numbers from 3 and all remaining places:

> l0–h0, h0–l1, l1–h1, h1–l2, l2–h2, l3–h4, l0–h5 (l = low, h = high), then copy 0: low 3 – high 3 – low 6 – …, and copies r = 1, 2, which begin **high**: high 3+r – low 3+r – high 6+r – … (A; the first version let all three begin low, which gives h4 and h5 three edges).

But the pattern cannot be repeated inside its own three copies: the first node of each has one edge spent (copies 0 and 1 are tied to each other, copy 2 to an old node), and then a copy would have to begin at a node with only one further edge, which is rigid. (The program finds none for L = 3 to 12, as the argument says.) How to get from 3 zigzags to very many is open. So for trees with leaves in plenty but long bare paths everywhere, **the start is missing**.

## 4. The corner right behind the start

All numbers up to T are used, sharply; the law of §2 wants a smooth edge of width εs. Near the corner new numbers alone do not suffice: place 2T+z needs two numbers that add up to it, and new–new pairs are few for small z. Old nodes with open edges help: low T−i with high T+i+z, for many i.

*Balance.* For every cut T′: (edges across T′ with place ≥ 2T′) − (those with place < 2T′) = Σ over the nodes below T′ of (degree−2). At the start, H open edges give H on both sides, so the sharp state is balanced up to a constant, whatever H is. No excess has to be carried away at once. The open edges that the corner does not use can be closed later, evenly over the places 2T to AT, A a large constant; at each moment they are then a small share of all edges.

*Is there room?* A linear program ([`scales_corner.py`](scales_corner.py)): cells near the corner; old open edges with density at most σ per number; behind the corner the strip law. **Observation** (cells of finite width, floating point):

| σ | leaf share λ | least leaf share in any number or place | old edges used |
|---|---|---|---|
| 1 | 0.3 | 0.2997 | 0.13 cells |
| 0.5 | 0.2 | 0.1999 | 0.16 |
| 0.3 | 0.1 | 0.1000 | 0.07 |
| 0.2 | 0.05 | 0.0500 | 0.03 |

So there is ample room at the scale of a cell. *Not shown:* the same inside the first cell. *No expected answer was written down before the run.* First runs said "infeasible", for two reasons of my own making: a component more for each open edge was not counted, and cells of width 1 for places force an alternating sum.

*By hand, a first form.* Let new–new edges have symmetric offsets of law φ (width W₁ small against σ), and let hooks low T−i to high T+i+z take the remaining share P(|offset| > z) of place z, spread evenly over 0 < i < W₁/σ. All places are right. The numbers are right in total, and wrong by a function with sum zero and positive first moment. A change of the width from W₁ to W₂ > W₁ gives such a function, with the opposite sign. So count and moment can be made right with no leaves at all; what is left must be corrected locally.

## 5. What is missing: two lemmas

*Since then: Lemma S is written out in [`STAGE.md`](STAGE.md), and the corner in [`CORNER.md`](CORNER.md), without Lemma K and without the condition on bare paths (both unrefereed). What remains is the last part, near the middle.*

> **Lemma K (corner).** *For every σ > 0 and λ > 0 there is a law as in §4 with exact shares at every number and place, all leaf shares ≥ μ(σ, λ) > 0, that becomes the law of §2.*

> **Lemma S (stage).** *There are a > 0 and s₀, depending on Δ, δ, ε, κ: let s ≥ s₀, let the state at s agree with the ideal one up to s^(−a) in all tests (as in ALMOST_ALL §4.3). Then the next κs nodes of the order can be placed so that all places in [s, (1+κ)s) and all numbers that are due are used exactly, and the state at (1+κ)s agrees with the ideal one up to ((1+κ)s)^(−a).*

With these two, the start (§3) with m a large constant, and the finish for the last stage, Target A would follow. The chances of failure at the scales add up to less than 1, or Lemma S is used as a plain statement and no chances are added.

**How Lemma S should go, and what is delicate.**
1. *Inner nodes:* as ALMOST_ALL §4, with pieces of s^(1/2−γ) nodes. Easier here: no hook places that run low.
2. *Leaves:* a nearly perfect random matching (Ehard, Glock, Joos). It leaves s^(1−γ′) numbers and places over.
3. *Exactness needs no switches before the last stage.* A place z left over: take a waiting leaf whose parent is on x ≈ z/4, kept for this purpose, and give it the number z−x ≈ 3z/4, which is not due for a while. A number y left over: take a parent on x between s and 2s, placed in advance, and the place x+y, not due yet. So the few errors are pushed outwards, where there is more room. This answers question (2) of the brief.
4. *The switches would not even work here.* With low and high fixed, every leaf edge has parent + leaf = place, without absolute values. So (sum of slots)+(sum of numbers) = (sum of places) must hold exactly, not only mod 2. Only the last stage, with |x−y|, is free of this.
5. **The real danger: errors that grow by a constant factor at each stage.** Over log(n)/κ stages a factor 2 would be a power of n. The way out: the law of each stage is computed from the actual state, so that it is *exactly* right in fractions (Switches, Lemma 2, does this for the finish), and only the new random error s^(−γ′) is passed on. One mode resists: the sum in point 4. It must be steered by the shift h of the stage, so h is chosen from the state too. This is where the proof has to be written with care, and I have not done it.
6. *Colours.* Low and high alternate along edges. A part of the tree whose two colours are unequal would use one end faster. Cut it into K pieces and turn some over; each turned piece costs one edge between two numbers at the same end, a *short* length. There are O(K) at each scale, so O(K log n) short lengths in all, which the last stage can miss. (The colour difference can be one more coordinate in Lemma 2.)
7. *Parity at the end.* If all degrees are odd, the parity condition of the finish holds by itself. Otherwise one node of even degree is placed last, on a number of the right parity.

**Question (3) of the brief,** how parts placed at different scales are joined: by the O(√s) open edges of Lemma 2, whose far ends get their numbers in advance.

**Larger degrees** (up to n^c): Lemma 2 and the start need changes; a node with a large constant number of neighbours is itself a start. Not looked at.

**Prior work.** Repairing scale by scale: iterative absorption (Barber, Kühn, Lo, Osthus). There the hard part shrinks to a small core; here the scales grow. Leaves used to finish an exact packing: Allen, Böttcher, Clemens, Taraz ([arXiv:1906.11558](https://arxiv.org/abs/1906.11558); packing, not graceful labelling). Steinitz's lemma is Classical.

## 6. For the referee

Status: §§1–3 unrefereed; §4 an Observation and a sketch; §5 a plan. Please look first at Lemma 2 (the two recursions) and at Proposition 1; then at whether point 3 of §5 can fail for a reason of counting.
