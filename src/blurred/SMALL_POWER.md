# Every tree: every length is right up to an arbitrarily small power of n (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_every_tree_small_power.md). This page builds on [`DEPTH_LOG.md`](DEPTH_LOG.md), which is unrefereed too; the changes to it are written out in section 4.

**Theorem (unrefereed).** For every ε > 0 there is a constant K(ε) such that the nodes of **every tree** on n ≥ 2 nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within K(ε)·n^ε of k.**

Nothing is assumed about the tree. By hand.

*Why it matters.* A graceful labelling is the same statement with error 0. For all trees the exponent was [6/13](../../notes/proofs/exponent_down_B_31dec.md); now it is as close to 0 as we like. The method of that proof, and walks along long paths, are not needed any more.

**Remark (a rate).** With the depth D growing like c·log log n the same proof gives an error of at most n^{K/log log n} for an absolute K (section 5).

![](../../figures/small_power.png)

*A tree with a long path, cut three times ([script](../figs/small_power.py) re-checks the numbering; its times were found by random tries, not by the plan). Red: the first cut. Every part between red nodes touches at most two of them, and the nodes where it touches (blue) belong to the second cut.*

## 1. The idea

[`DEPTH_LOG.md`](DEPTH_LOG.md) numbers all trees of a fixed depth with an error of a power of log n. A long path has no small depth. The brief proposed layers of long pieces that are walked; then a piece is spread over time, and so is what hangs at it. **That is not needed. Cut the tree at about n^β nodes, so that all parts are smaller by a factor n^β and *touch at most two* cut nodes. Do the same in every part, and always put the nodes where the part touches the outside among its cut nodes.** Then the smaller parts touch only the cut nodes of their own part. After about 1/β rounds nothing is left.
So *every* tree is a tree of small node *sets*, of depth about 1/β. A path of n nodes too: cut it at n^β equally spaced nodes, and so on. Each set is placed at one moment, as a single node was before.

What is new to check: a set can be joined to its parent set by two edges, and it has several nodes with few edges among them. So the edges of one layer are not as many as its nodes. The numbers fit all the same, *set by set*: identity (1).

## 2. Cutting

**Lemma 1.** Let C be a connected set of m nodes of a tree, Q ⊂ C with |Q| ≤ 2, k ≥ 2. There is S with Q ⊂ S ⊂ C, |S| ≤ 2k+1, so that every component P of C without S has at most m/k nodes and is joined to S by one or two edges.

*Proof.* Let the root be a node of Q (any node if Q is empty). Going from the bottom up, mark a node when more than m/k nodes at or below it are not yet cut off by marked nodes; it cuts these off. That marks fewer than k nodes. Mark Q and the root: at most k+1 in all. Add for any two marked nodes the lowest node that is above both: this at most doubles the number, |S| ≤ 2(k+1)−1.
P has at most m/k nodes. One edge at most leads from P upwards. If two edges led from P down to s, s′ ∈ S, the lowest node above both would be in P and in S, a contradiction. ∎

**The tree of sets.** k := ⌈n^β⌉. Take C = the whole tree, Q empty. S is the *top set*. For every component P let Q_P be its nodes joined to S, one or two; apply the lemma to P and Q_P, and so on. All edges leaving P end in Q_P, so in the next set S_P. **So every edge of the tree lies inside a set or joins a set to its parent set.** Parts at depth i have at most n/k^i nodes, so the depth is at most D := ⌈1/β⌉ + 1.

For a set v: s_v = number of its nodes, at most 3k; e_v = number of edges inside it; c_v ∈ {1, 2} the number of edges to its parent set.

  **Identity. Σ over the child sets w of v of (c_w − 1) = s_v − 1 − e_v.** (1)

*Proof.* Let C_v be the part of v (v and all below), connected, so with |C_v| − 1 edges. These are e_v, and for each child set |C_w| − 1 + c_w. And |C_v| = s_v + Σ|C_w|. ∎

(For a path cut at s nodes without neighbours: s−1 parts with two edges each. Right.)

## 3. Placing a set

Colour the tree with two colours, 0 and 1, neighbours different. **A set has the *orientation* + if its nodes of colour 0 are low and those of colour 1 high, and − if the other way round.** All nodes of a set are placed at one moment.

* *An edge inside a set placed at T:* its ends are a low and a high node, slot T.
* *A child set at T with the orientation of its parent set at p:* each of the c_w edges joins a low and a high node, slot (p+T)/2.
* *With the other orientation:* two low or two high nodes, length |T−p|/2, slot n′ − |T−p|/2.

So "low, high" for a node becomes "+, −" for a set. The one change: in [`DEPTH_LOG.md`](DEPTH_LOG.md) a child normally goes to the end *opposite* to its parent; here a child set normally gets *the same orientation* as its parent set. Both edges of a set with c_w = 2 go to the same parent set, so they have the same slot.

**Same stretches as before.** Parent sets + at p, parent sets − at q; each spreads child sets with the same total number of edges c evenly between p and q, with its own orientation: the slots are even between p and q. Lone stretch: parent set at p, child sets even over [p, n′], half with each orientation: slots even over [p, n′].

## 4. The plan

Take [`DEPTH_LOG.md`](DEPTH_LOG.md), sections 2 to 5, with "node" replaced by "set", "child" by "child set", "end" by "orientation" (+ for low), and U = the top set. All sets have height at most D−1. What changes:

1. *The list V.* **V(v) = (1; number of nodes of colour 0; of colour 1; e_v; c_v; for every family G of smaller height the sums over child sets w in G of V(w)_i V(w)_j).** Its entries are still whole numbers ≤ n^K and its length r is still a power of log n. So Lemma 1 there (families, regular with L a power of log n) holds word for word. All sums of s_w, c_w, e_w over child sets in a family are linear in V(v).
2. *Z*: at most D·N₀ sets, N₀ a power of log n. They are placed at the start with the top set, all with orientation +. **U := all these sets;** together at most Λ^{4D+7}·3k nodes. Edges between two sets of U or inside one, and edges from Z to its parent sets, are given up: at most 3|U|.
3. *Mass* μ is the number of tree nodes below v; the nodes of a set count when it is placed: in the clock a stretch b of F holds 2x_b(Σ s_w) for the child sets themselves. So (6) there still reads: *the planned number of nodes before y is y.*
4. *Groups:* sets of orientation + for even j, − for odd j. Children keep the orientation. In the last stretch, and for child sets of U: each orientation with chance ½. The choice lemma gets the prefix counts of every lane, separately for child sets with their parent's orientation and with the other one.
5. (4), (5), (7) and the shares are statements about sums of V over sets, about + and − in place of low and high, and about n′; nothing in their proofs uses that a set is one node. n′ = number of nodes in the families, |F| = number of sets, and still |F|·μ_F ≤ n′. (n′·|F_ℓ|/|F_q| in (3) is about numbers of sets.)

As P₊ and P₋ agree up to E units *for the number of nodes of each colour*, low and high are used equally: low nodes are colour 0 in + and colour 1 in −. An error of E units in s, e or c is at most K·r·E·3k. So all errors in numbers of nodes and edges are those of DEPTH_LOG times 3k.

## 5. The count

Write δ for any number that is at most Λ^{4D+7}·K·k. For a quantity a linear in V and a family F, let A_F(a, y) be the planned amount of a on the sets of F before time y, even in each stretch of the parents, both orientations together. From DEPTH_LOG section 5: *the real sets of F, and of each lane into F, before y carry this amount up to δ.*

**Before planned time y there are y ± δ nodes, half at each end up to δ.** So numbers and times are the planned ones up to δ.

**Planned slots below x number x ± δ.** *Proof.*
*Edges inside sets* of F have slot = time of the set: A_F(e, x) ± δ of them are below x.
*Edges to parent sets,* lane (F, G): if the child sets were even in the stretches, section 3 gives slots even in each stretch, as many as c-weighted sets of G. As in DEPTH_LOG, really they are off by δ. Over all lanes into G: A_G(c, x) ± δ.
So the number of slots below x is Σ_F A_F(e + c, x) ± δ. The planned number of nodes before x is Σ_F A_F(s, x) = x. The difference is

  Σ_G A_G(c − 1, x) − Σ_F A_F(s − 1 − e, x).

Sort the first sum by the family F of the parent set. By (1), for v in F, the child sets in families have together Σ(c_w − 1) = s_v − 1 − e_v − z_v, with z_v the number of child sets in Z with two edges. At a moment t_j of F the planned amount of c − 1 on child sets of F is Σ_{b<j} 2x_b(s−1−e−z) = P₊(t_j) + P₋(t_j) up to 2E units (DEPTH_LOG, (5): this does not add up over b), and that is A_F(s−1−e−z, t_j) ± δ. Between two moments of F both change by at most what one stretch holds, δ (0 ≤ Σ(c_w − 1) ≤ 3k for each set). The z_v add up to at most |Z|. Child sets of U: Σ(c_w − 1) ≤ |U| in all. So the difference is at most δ, over at most R families. ∎

**Real slots.** For a low and a high node the slot is (low number) + (number from the top); for two low or two high nodes the length is the difference of their numbers. So a real slot is the planned one up to δ, and by the statement just proved real slots below x number x ± δ, for every x. Now length > t means slot < n−1−t. So the number of edges of length at most t is t ± δ, for every t:

  **error ≤ K·Λ^{4D+7}·n^β,** Λ = (log₂ n)^{κ(D)}, D = ⌈1/β⌉ + 1.

Take β = ε/2. ∎

**The rate.** By the remark in DEPTH_LOG the exponent κ(D)(4D+7) is at most K^D. So the error is at most n^{1/(D−2)}·(log₂ n)^{K^D}. With D = c·log log n and c small, K^D ≤ √(log n), and the second factor is n^{o(1/log log n)}. This gives n^{K/log log n}.

## 6. The plan run on real trees

[`small_power.py`](small_power.py), `sh small_power.sh` (about a minute), [output](small_power.out). It cuts the tree by Lemma 1, places the sets by the plan with the nested moments and the clock of [`merged.py`](merged.py), and counts the error from the edges. It asserts for every tree: each part touches at most two cut nodes, sizes as in Lemma 1, identity (1), every number once.
**Simpler than the proof:** families are "same height, same c", kinds with fewer than 60 sets go to the start; groups have about 10 to 20 sets per orientation, too few for exact shares with this many quantities, so the program takes the nearest ones. So it tests sections 2, 3 and 5, not the families lemma nor the existence of exact shares.
**Control:** the same, with every second layer turned over (orientation opposite to the parent's).

| tree | n | error | control | √n |
|---|---|---|---|---|
| 300 paths of about 300 nodes at one node | 90,309 | **279** | 16,581 | 301 |
| 1,500 such paths | 450,466 | **204** | 86,281 | 671 |
| 3,000 such paths | 900,220 | **234** | 173,223 | 949 |
| one path | 300,000 | **406** | 69,931 | 548 |
| one path of 40,000 nodes, a hub with 0 to 12 leaves at each | 318,871 | **339** | 154,365 | 565 |
| 2,000 paths of about 130 nodes with leaves, light and heavy ones | 724,180 | **364** | 475,873 | 851 |
| random tree | 60,000 | **72** | 15,811 | 245 |
| random tree | 300,000 | **147** | 92,996 | 548 |
| random tree of large depth (parent among the last 30) | 100,000 | **414** | 30,827 | 316 |
| the same, groups of 20 | 400,000 | **872** | 145,083 | 632 |

**The error does not grow with n while cut size, depth and group size stay the same** (first three rows). It is about the number of nodes in a few groups.
* A single path has error 0 by the usual zigzag; it is here because it is the tree that DEPTH_LOG cannot do. These are not good numberings of easy trees, but a test that the counts of section 5 are right.
* At these sizes the constants matter more than the powers: the random trees of large depth are above √n (also with 400,000 nodes and groups of 20: 872 against 632).

## 7. What next

* **From n^ε to a power of log n.** The loss n^β is the size of a set; the depth is 1/β. With sets of bounded size (k = 2) the depth is about log₂ n and the errors of the layers must not multiply. In DEPTH_LOG they do, because V holds products. This is now the one obstacle; see section 7 there.
* **From small error to error 0.** Nothing here gives an exactly graceful labelling. What the plan leaves free: the order inside each group, and which of many equal sets goes where. Whether that freedom can absorb n^ε wrong lengths, as absorption does for [large trees of bounded degree](../../notes/large_trees_claim_map_27dec.md), was not looked at.

## 8. Credit and prior work

The aim, and that a fixed number of layers must suffice: the helm's brief (its layers are pieces with few ends, to be walked). Cutting at few nodes so that parts touch at most two of them is a standard tool for trees (closing a set of nodes under lowest common ancestors); here with the touching nodes put into the next cut. New here: sets with orientation, identity (1), the count. The plan is that of [`DEPTH_LOG.md`](DEPTH_LOG.md). No new search was made; the brief records that no result of this kind for all trees was found on 31 Dec.

## 9. Where to attack

1. Everything in DEPTH_LOG, section 9: this page stands or falls with it.
2. Section 4, point 5: that nothing there uses that a set is one node. In particular (7)(b), the clock, where nodes and sets are both counted.
3. Section 5: the difference of slots and nodes; that the terms telescope, and the last stretch.
4. Child sets of the top set and of Z with two edges to it.
5. The constants when k = n^β multiplies the errors: that k enters once and not once per layer.

*On point 5:* k enters only when sets are turned into nodes and edges. M, E, ρ, L and Λ count sets, and depend on k only through the size of the entries of V, so through log n.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| cut, cut nodes | the nodes taken out so that the tree falls into small parts | red |
| part | what is left between cut nodes; touches at most two of them | the nodes between red 0 and red 1 |
| set | the cut nodes of one part, all placed at one moment | blue 31, 30, 29 |
| top set | the cut nodes of the whole tree | red |
| parent set, child set | the set of a part, and the sets of the parts inside it | red; blue |
| orientation | which colour is low | |
| s, e, c | nodes of a set, edges inside it, edges to its parent set | |
| family, lane, stretch, moment, group, share, clock, unit, mass, slot | as in DEPTH_LOG and EVERY_DEPTH | |
