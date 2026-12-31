# The corner behind the start: a few edges by hand, and no condition on bare paths (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_stage_repairs.md), part 2 · continues [`SCALES.md`](SCALES.md) §§3–4 and [`STAGE.md`](STAGE.md) · check [`corner_check.py`](corner_check.py) ([output](corner_check.out)), picture [`corner.py`](../figs/corner.py) · *read by referee A ([report](../../tools/meet/referee/corner_A.md)): stands after three small repairs; they are made here and marked (A)*

## 0. What was found

**The corner needs no table and no law.** Number a path back and forth from both ends of the line, as before. A *fixed* number of lengths and numbers behind it is then used one by one, with the far ends so far in that they disturb nothing. After that the stages of STAGE start.

**The condition "no bare path of more than C nodes" is not needed any more.** It is enough that the tree has leaves in plenty: somewhere in such a tree there is a short path with many branch nodes, and that is all the start asks for.

> **Proposition 2 (unrefereed).** *For all Δ, δ > 0 and all s₀ ≥ s₀(Δ, δ) the following holds. Every tree with degrees at most Δ, with at least δn leaves and with n large, has an order of its nodes and a placing of the first few of them that is a state at the start of the first stage of STAGE.*

With Lemma S this carries every such tree from the ends of the line up to places of order N/100. From there to the middle: [`MIDDLE.md`](MIDDLE.md). So the target is now larger:

> **Target A⁺** (Conjecture)**.** *Trees with degrees at most Δ and at least δn leaves, n large, are graceful.*

![a graceful tree of 40 nodes and its linear diagram, the start in colour](../../figures/corner.png)

*A real graceful tree with 40 nodes. Blue: a path, numbered 0, 39, 1, 38, …; it uses the lengths 39 to 25. Orange: the next lengths 24, 23, 22, 21, each from an old node (1, 2, 3, 6) to a number far in. Green: the numbers 8 and 31, the first free ones at both ends, each on a separate edge with its partner far in. (The rest of the tree was made to fit by a random search; the labelling is re-checked. In the proof "far in" is much farther.)*

**Words.** *Slot*: an old node with an edge to a node that has no number yet (in the picture: 1, 2, 3, 6). *Depth* of an old node: how many numbers it lies before the corner. *Early numbers*: those due in stages before the first one. Others as in STAGE.

## 1. The origin can be moved

Let the path have 2T nodes. It uses the numbers 0, …, T−1 at both ends and the places 0, …, 2T−2. Write

> low number T+u, high number T+u′ (from its end), place 2T+v. Then **u+u′ = v**.

So in the coordinates u, v everything in STAGE is as before: it uses only "x+y = place" for edges between opposite ends. From now on s, "scale", "[1.2s, 1.9s]" and so on are meant in u and v. Old nodes have u = −i, i = 1, …, T: i is the depth. Free are all u ≥ 0 and all v ≥ −1.

An edge from an old node at depth i to a new number y at the other end has the place y−i. **So a small place can have a far number:** place v and number v+i. Here is the difference to a start from nothing, where place v needs two numbers ≤ v.

## 2. A short path with many branch nodes

**Lemma 5.** *For all K there is m₀ = m₀(K, Δ, δ) such that every tree with degrees ≤ Δ, at least δn leaves and n ≥ m₀ contains a path with at most m₀ nodes, K of them branch nodes.*

*Proof.* Forget the nodes with two neighbours. This gives a tree R whose nodes are the leaves and branch nodes, at least δn of them; its edges are the bare stretches. At most n/C₁ stretches have more than C₁ inner nodes. Cut them: at most n/C₁+1 parts, so one part has at least δC₁/2 nodes of R (n ≥ C₁). Its degrees are at most Δ, so it contains a path with K+2 nodes as soon as δC₁/2 ≥ Δ^(K+3). The inner nodes of this path are branch nodes, and the stretches on it have at most C₁ inner nodes. ∎

(C₁ grows very fast with K. This does no harm: K is a constant.)

## 3. The start

s₀ is given: the scale of the first stage j₀. Take K = 100Δs₀², the path P of Lemma 5 (one more or one less node, so that it has 2T nodes), and number it back and forth. Each branch node of P is a slot. At one end there are at least K/2−1 slots; say the low end. As they have different depths, at least K/2−1−s₀² of them have **depth i ≥ s₀²**. All coins of STAGE for the numbers u ≥ 0 and the places v ≥ −1 have been thrown. (u = 0 counts as early.)

**(a) The places v = −1, 0, …, s₀−1.** One after the other: choose a slot of depth i ≥ s₀², not used yet, such that the high number v+i is free. Give v+i to the neighbour of the slot that is not in P. Each earlier step rules out at most two slots. ∎

**(b) The early numbers** (those whose stage is before j₀): all lie in 0 ≤ u ≤ s₀, and there are s₀+O(s₀^(2/3)) of them, at both ends together. For each one, u, take an edge of the tree with both ends far (more than 4 steps) from all nodes used so far. Put one of its ends on u and the other on a number g ∈ [s₀², 3s₀²] at the *opposite* end, such that g and the place u+g are free. Each earlier step rules out O(1) values g. ∎

Now all places v < s₀ and all early numbers are used. Everything else that was used, at most 4s₀ elements, lies at s₀²−1 or beyond. *At a scale s ≥ s₀²/4 this is at most 8√s elements.* All counts in STAGE are at least s^(1−Ka₀), so they do not feel it.

*Checked* by a program on random trees of 6,000 nodes and more, with paths with branch nodes at random gaps put in: for s₀ = 4, 6, 8 the start succeeds in 10 of 10 trees each; all numbers and all lengths are different. (Expected before the run: always, if the path has clearly more than 2s₀²+8s₀ branch nodes.)

## 4. The order

Let B be the set of nodes placed so far, |B| ≤ 2T+4s₀+…, a constant; ∂B its neighbours outside, at most Δ|B|. The nodes of ∂B are bound to old numbers, and there may be too many of them for the first stages. **So they wait:**

1. *First a part X far from B* (A). B may have about s₀ components, and X must not touch many of them. Let S be the smallest subtree that contains B, Z the nodes outside B with three or more neighbours in S (fewer than B has components), and W the set B ∪ Z with all neighbours; |W| ≤ C|B|. **A component of T−W has at most 2 edges to W:** if it meets S, then in a stretch of nodes with two S-neighbours each, and it has no other neighbour in W; if not, it hangs by one edge. T−W has at most Δ|W| components. Those with leaf share below δ/2 have together at most δn/2 leaves; so one of the others, B₀, has at least δn/(3Δ|W|) leaves. Order B₀ by SCALES Lemma 2 (with one node as path; halve down to √s₀ nodes), and let X be its first T₁ = (Δ|W|)⁴ nodes. In X every beginning of s ≥ s₀ nodes has at most C√s edges out, and windows have leaf share ≥ δ/2−o(1).
2. *Then the rest,* by SCALES Lemma 2 with B ∪ X in the place of the path, which may be disconnected (A). The path enters there in two ways: by the number of its edges outwards, here at most Δ|B|+C√T₁ ≤ 2C√T₁; and as the smallest level of the halving. For the rest, halve down to about √T₁ nodes: the recursions for pieces and open edges work at any size, the first √T₁ nodes add O(√T₁) open edges in whatever order they come, and the leaf share drifts by O(T₁^(−1/4)). So a beginning with s ≥ T₁ nodes has at most C(√s+√T₁) ≤ 2C√s edges out. Prefix counts are fair up to a square root on both sides of the change, so a window of s^(3/4) nodes across it also has leaf share ≥ δ/2−o(1).

The nodes of ∂B now come at scales s ≥ T₁, at most Δ|B| ≤ s^(1/4) of them. They have a neighbour in another parcel, so they are *end nodes* (STAGE 4.1). For an old neighbour at depth i the place is y−i with y ≥ 1.2s, i ≤ T ≤ s^(1/4): beyond s_{j+1}, as needed. (At the same end: the short length y+i.) The leaves' share λ in STAGE is δ/8 instead of δ/4.

## 5. This is a state at the start of stage j₀

| point in STAGE §3 | here |
|---|---|
| 1. places below s and numbers of earlier stages used | (a), (b) |
| 2. in advance only dedicated elements | or one of the ≤ 5s₀ elements of the start (with the repairs of stage j₀), all ≥ s₀²−1 |
| 3. edges between placed nodes used | P, (a), (b): the nodes in (b) are far apart, those in (a) are neighbours of different nodes of P (a tree has no cycle) |
| 4. short lengths | none |
| 5. kept leaves of the stage before | there are none. **In stage j₀ slots do their work:** a left-over place z ∈ [s₀, (1+κ)s₀) gets a slot of depth i ≥ s₀² and the number z+i, as in (a). There are ≥ 40s₀² slots left, and at most s₀ are needed. (A) The neighbour that gets the number is taken out of the order; its other neighbours, fewer than Δs₀ in all, are in the rest and come at s ≥ T₁. Left-over numbers use kept leaves of stage j₀ itself. |

*The counts.* STAGE §3 compares nodes, numbers and edges "from the beginning". Take stage j₀ as the beginning: numbers due and places due agree up to O(s^(2/3)) at each scale (typical), up to the elements used in advance, and up to the components formed since then, C√s. The components of the start enter only when two of them are joined later: at most about s₀+2 times, all at s ≥ T₁, far below √s (A). The s₀+1 numbers of §3(a) all lie at one end, but at scales s ≥ s₀²/4, so they are at most 4√s there.

So Lemma S can be used from j₀ on, and Proposition 2 is proved. ∎

## 6. What this leaves out, and what is left

* *Lemma K of SCALES* asked for a law with positive leaf shares at every number and place near a sharp corner. It is not needed, and it is neither proved nor refuted. *The linear program in SCALES §4 is not used any more.*
* *A bare zigzag is rigid* (SCALES §3) stays true. It is no obstacle: the path only has to have branch nodes, and it may be chosen anywhere in the tree.
* *The last part,* from places of order N/200 to the middle: [`MIDDLE.md`](MIDDLE.md), unrefereed. For it a node q and its neighbours are kept back from the beginning: they are left out of P, B and the order. **What remains is a forest, not a tree.** It has at most Δ² components (q and its neighbours are at most Δ+1 nodes) and at least δn−Δ leaves; so one component has at least (δn−Δ)/Δ² leaves, and a leaf share of at least δ/(2Δ²). Lemma 5 is applied to this component, with δ/(2Δ²) for δ; its branch nodes and their neighbours are not among the nodes kept back. The order of §4 is made for the whole forest: Lemma 2 of SCALES cuts and halves in the same way, with at most Δ² components more.
* *Trees with few leaves* (paths with o(n) leaves) are not reached: the stages need leaves.

## 7. For the referee

1. §1: that nothing in STAGE uses the origin 0 (I went through §§1–4: sums x+y = z, ranges relative to s, and lengths N−z only to keep them apart from the short ones).
2. §4, point 2: SCALES Lemma 2 with a start set that is not a path; it may be disconnected.
3. §5, the counts with the beginning at j₀.
4. Order of the constants: Δ, δ; those of STAGE; s₀; K, C₁, T; T₁; n.
