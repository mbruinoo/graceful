# Bounded degree: every number used a constant number of times (k = n/C) (30 Dec 2026)

**Theorem (status: superseded by [`constant_B_30dec.md`](../../notes/proofs/constant_B_30dec.md), Proved).** For every Δ there is C = C(Δ) such that for every k ≥ 2, **every tree with at most Δ edges at each node and n ≥ C·k nodes is k-gracious.**
No condition on the leaves. The argument is elementary and uses no probability: copies of small pieces are numbered so that they are exactly balanced, the few nodes left are numbered one at a time, and M. Hall's theorem with
Erdős–Ginzburg–Ziv finishes, as in [`BOUND.md`](BOUND.md) §8–§9. C is astronomically large.

It replaces n ≥ const·k ln k (BOUND.md) by n ≥ C·k for bounded degree: the order of k is now right, each remainder being used a constant number of times.

## Prior work (first hour: reading)
[Müyesser and Pokrovskiy, *On the Graham–Sloane harmonious labelling conjecture*](https://arxiv.org/abs/2509.05280) (v2, §6, read) say their methods "can confirm Hovey's conjecture for k ≫ Δ and all trees with Δ(T) ≤ Δ" (labels and **sums** balanced mod k),
"although a formal proof would require a slight strengthening" of their embedding theorem, and give no details. That claim, if written, contains the sums analogue of the theorem above and more. It does not cover **differences** (k-gracious);
of a difference colouring they say only that they believe their methods would settle a rainbow version (their Conjecture 6.2). A written proof for differences was not found (two further searches;
[Adamaszek, Allen, Grosu and Hladký](https://arxiv.org/abs/1608.01577), seen as abstract, label with distinct differences from (1+γ)n numbers, a different property). Montgomery, Pokrovskiy and Sudakov's Ringel paper was not read.

## Words
| word | plain meaning | example |
|---|---|---|
| top, bottom | the two colours; length = number of top end − number of bottom end, mod k | a path alternates |
| free node, I | a node numbered last: a leaf (case A) or the middle of a 5-node stretch (case B) | |
| core H | the tree without I; in case B the two neighbours v, w of a free node are merged into one node | |
| piece, shape | a small connected part of H left after deleting some nodes; its shape records colours, degrees, leaves, h | a path of 3 nodes with a free leaf on the middle one |
| copies | 2k pieces of one shape, numbered together | k = 3: six of them |
| pattern | what a free node sees: the number z beside it (and h) | |
| load | how often a number or length is used by nodes outside the copies | |

## 0. Setting
n = m + 1. Wanted: the numbers on nodes as often mod k as in 0..m, the lengths as often as in 1..m. S = 0 + 1 + … + m.
**Case A:** at least n/9 leaves. I = the leaves of the commoner colour, coloured top; q = |I| ≥ n/18; H = T − I. Put δ = 1.
**Case B:** fewer. By BOUND.md §2 there are q ≥ n/18 nodes u of one colour (top), with disjoint closed neighbourhoods, each of degree 2 with both neighbours v, w of degree 2. Delete u and merge v, w: the tree H. Fix h_u ∈ {0, 1}, with h_u = 1 for ⌈q/4⌉ of them.
A number z on the merged node means z on v and z + h_u on w. Put δ = 2.
Either way H has degrees at most Δ (≥ 2), a numbering z of H numbers T − I, and the lengths of the edges of T − I are the lengths of the edges of H shifted by constants.

**Sum condition** (BOUND.md §9 step 1, from step B): the wanted counts can be completed on I only if Φ := Σ_{r∉I} (w(r) − δ)·x(r) − (1 − δ)S ≡ 0 (mod k), where w = +degree (top) or −degree (bottom).
In terms of z: Φ = Σ_{a∈H} c_a z_a + constant, with integers c_a = w − δ, or −8 on a merged node. In case A, z = 0 solves Φ = 0. In case B, gcd(k, all c_a) = 1.

## 1. Copies that are exactly balanced
**Lemma A.** There are functions t, b on the 2k names c = (i, e), 0 ≤ i < k, e ∈ {0,1}, such that t, b and t − b each take every remainder exactly twice.
*Proof.* t = i. For odd k, b = 2i. For even k let ε = 0 for i < k/2 and 1 otherwise, b = 2i + ε if e = 0 and 2i + 1 − ε if e = 1. For e = 0 the values of b are the even remainders (i < k/2) and then the odd ones, each once, and t − b = −(i + ε) misses k/2 and takes 0 twice.
For e = 1, b is again each remainder once, and t − b misses 0 and takes k/2 twice. Together, each twice. ∎

So give 2k copies of a coloured forest the names c, its top nodes the number t(c) and its bottom nodes b(c), plus any constant per position. **Each node position runs through every remainder twice, and so does each edge's length.**

## 2. A reserve for the sum condition
The c_a take at most 2Δ + 4 nonzero values. For each value taken at least twice put two such nodes in F; a value taken once, put that node in E. So |F| + |E| ≤ f := 4Δ + 8. Let g = gcd(k, the values in F); F is not empty, so g ≤ Δ + 8.
Every nonzero c_a outside E is then a multiple of g, so Φ mod g depends only on the numbers on E; choose them in {0, …, g − 1} with Φ ≡ 0 (mod g). (Possible by §0, as g divides k.)

## 3. Cutting and copying
Root H. From the bottom up, delete a node whenever what still hangs from it, itself included, has more than s nodes. With F and E this is a set Z of at most f + n/(s+1) nodes, and every component of H − Z has at most s nodes.
Record for each component its rooted shape, with each node's colour, degree in T, and (case A) its number of leaves in I, or (case B) whether it is merged, its h, and **which of its edges leave from w** (those lengths carry the +h; the others leave from v).
Then equal positions, nodes and edges alike, carry equal constants in all copies. There are at most N = N(Δ, s) shapes.
Of each shape take as many groups of 2k components as possible and number each group by Lemma A. Let W be Z together with the fewer than 2k components per shape left over: |W| ≤ f + n/(s+1) + 2ksN.
With ε > 0 small (below), s = ⌈2/ε⌉ and C ≥ 4sN/ε, **|W| ≤ 2εn**. The groups use every number equally often, every length equally often, and add nothing to Φ (each position sums to k(k−1) ≡ 0, and its constants 2k times).
No edge of H joins two different components, so every other edge has an end in W.

## 4. The rest, one node at a time
Let λ = ⌈2f(Δ² + 4)|W|/k⌉ + 1. Number E as chosen in §2. Then take the nodes a of W outside E and F one at a time, and give a a number z such that no number it puts on a node of T, and no length it makes with an already numbered neighbour, already has load λ.
At most 2|W|/λ numbers are that full, forbidding at most 4|W|/λ values of z; at most Δ|W|/λ lengths are, and a has at most Δ edges. So fewer than k/(2f) values are forbidden, and a choice exists.
Last, F. We need Σ_F c_a z_a ≡ a given element of gZ_k. Take a uniformly random solution. Each z_a is uniform on Z_k, because the other nodes of F, which include the twin of a, still have coefficients generating gZ_k ∋ c_a z_a.
So each node of F hits a forbidden value with probability below 1/(2f), and some solution avoids all. (This is counting, not chance.)
**Now T − I is numbered, Φ ≡ 0, and W uses each number and each length at most μ = λ + f(Δ + 3) times.**

## 5. Flat wanted counts and flat patterns
Let N_y, M_l be what is still wanted from I: Σ N = q, Σ M = δq. The wanted counts of the whole tree differ by at most 1 between remainders, the groups contribute equally, and W between 0 and μ. So **N_y = q/k ± (μ+1) and M_l = δq/k ± (μ+1)**.
A *pattern* is the number z on the core neighbour of u ∈ I (with h_u). Free nodes whose core node lies in a group give **exactly the same number of every pattern** (for each h), since that position runs through every remainder twice.
At most Δ|W| free nodes are outside, so every pattern (z, h) has at least P ≥ (q/4 − Δ|W|)/k free nodes, that is P ≥ (1/72 − 2Δε)·n/k.
Choose ε = 1/(10⁵ f Δ²). Then μ ≤ n/(10⁴k) + const and P ≥ n/(80k); so for C large P is many times μ.

## 6. Finishing
**Lemma B (swapping).** d pairs p, each with a top t_p and a type h_p; a multiset of d numbers, each value at most β times; each top on at most B pairs. At most k pairs may be reserved, with numbers fixed so that no pattern (z, h) = (y − t, h) is used twice by them, and then d ≥ 2k.
If K − 1 > 2(β + 2B), the numbers can be given to the pairs so that no pattern is used more than K times.
*Proof.* Start anyhow. Let pattern (z₀, h₀) be used more than K times, by an unreserved p. Call a pattern full if used at least K − 1 times; for each h at most d/(K−1) are. An unreserved p′ is bad if y_{p′} − t_p is full for h_p (at most βd/(K−1) of them)
or y_p − t_{p′} is full for h_{p′} (at most 2Bd/(K−1)). There are at least d/2 unreserved pairs, so some p′ is good. Swap y_p and y_{p′}: the patterns that gain were not full and stay at most K, and (z₀, h₀) loses. The total excess over K falls. ∎

**Case A.** s₀ = min(all N_y, M_l) ≥ 0, a_y = N_y − s₀, b_l = M_l − s₀, all at most β ≤ 2μ+2. Make d = Σa = Σb pairs, one per unit of b_l with top l, and apply Lemma B (one type, B = β, K = P − 2).
Give each pair (y, l) its own free leaf of pattern y − l. The other q − d = k s₀ free leaves have z adding to 0 (mod k), by Φ ≡ 0. By Erdős–Ginzburg–Ziv split them into blocks of k adding to 0, and give each block, by Hall, numbers y using every value once with every y − z once. ∎

**Case B** is BOUND.md §9 steps 4–8 (the proof there, kept though a shorter one of Theorem C has replaced it) with two changes. Take s₀ = min(min N, ⌊min M/2⌋) − 8, so a_y ≥ 8, b_l ≥ 16, both at most β ≤ 3μ + 30. Cut b into pairs of types 0 and 1 and fix the number of moves exactly as there; this fixes the sum Z of all y − top and the number t₁ of type 1 pairs, whatever numbers the pairs receive.
*In place of Chatterjee:* reserve, for each v ∈ Z_k, one double pair with top 2v and give it the number v (its pattern is −v, type 0; enough doubles remain for this). Apply Lemma B with K = P − 2.
Then, with S₁ = Σ z over the free nodes with h = 1: take any type 1 pair, with number y, put v = y + S₁ − Σ_{type 1}(y − top), and swap its number with that of the reserved pair of v. Now Σ_{type 1}(y − top) ≡ S₁, and two patterns gained one each.
Step 8 of §9 then finishes unchanged. ∎

## 7. It runs
`python3 check_constant.py` carries out §1–§6 and recounts the whole tree (swaps and tie-breaks use a random generator; nothing else does). Trees of 60,000 nodes with at most 3 edges per node, two each, pieces of at most 6 (bushy) or 12 (long paths) nodes:
**all 32 runs finish**, for k = 2, 3, 8, 11, 30, 31, 64, 101, in both cases. The program also checks directly that the lengths inside the copies are exactly flat; leaving the record of w's side out of the shape (the omission in the first text, found by the acting helm's reading) makes that check fail.
The wanted counts left for the free nodes differ by 1 to 7 between remainders, as §5 says. Control: all copies numbered alike fails. (For odd k the program uses groups of k. The sizes are far below what the constants of §5 ask.)

## 8. What is left
* **The constant.** s is about 10⁶Δ³ and N(Δ, s) is exponential in s. The run shows the construction working at C ≈ 600, with the loads kept low greedily instead of by λ. A proof with a moderate C is not attempted.
* **Unbounded degree** breaks at §3 (infinitely many shapes) and §4 (a node with many edges). With Δ growing very slowly with n/k the same text works.
* **Own lead (expectations, not checked).** (i) Lemma A with b replaced by −b gives sums in place of differences, so the same proof should give the A-cordial statement for cyclic groups, with a proof where Müyesser and Pokrovskiy give a claim.
 (ii) The only use of bounded degree in §3 is that shapes repeat. For trees built from few shapes (paths, caterpillars with short leaves) C should be modest.
 (iii) The method needs each shape about 2k times, so it cannot reach k comparable with n, where the conjecture is (k > 2m).

## 9. Unbounded degree, fewer than k leaves at each node (an hour's thought; nothing here is proved except the lemma)
**Lemma (a node of any degree).** Let k pieces of one shape hang from already numbered nodes whose numbers z_j (with multiplicity) add to 0 mod k. Then they can be numbered so that every position and every length, **including the edge to the parent**, is balanced.
*Proof.* Hall gives root numbers t_j using every remainder once with every t_j − z_j once. Number the rest of piece j by Lemma A as the copy i = t_j: every position is a function of the root's number. (For even k take such blocks in pairs, e = 0, 1.) ∎

By Erdős–Ginzburg–Ziv all but fewer than 2k pieces of each shape fall into such blocks. So a large degree does not by itself spoil the balance.
**Expected, not written:** if the nodes of degree above a constant Δ, with their paths to the root, are at most εn in all, the theorem survives whatever their degrees: number that upper part first (each node sees only its parent),
treat the small pieces hanging from it by the lemma and the rest as in §3–§6. It needs a share of the free nodes to sit in full groups.
**Where it stops.** (a) Nodes of intermediate degree (above any constant, below about k times the number of shapes) spread deep in the tree: the pieces below them have to be grouped before their parents are numbered.
(b) The first shape that never repeats: **a small tree with a bunch of leaves at each node, all of different sizes below k.** With n = Ck the core has only about C nodes, no number beside a leaf is plentiful, and Lemma B has nothing to swap with.
(If the core is a path this is a caterpillar, graceful and so k-gracious for a different reason; the obstacle is to the method, not a counterexample.) Here what is known to us is still [`BOUND.md`](BOUND.md) Theorem B's order k² ln k.
So "all trees with fewer than k leaves per node, n ≥ Ck" is not obtained.
