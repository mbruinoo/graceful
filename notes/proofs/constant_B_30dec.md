# Bounded degree, n ≥ C(Δ)·k: every finite abelian group with k elements (reader B, 30 Dec 2026)

**What is proved here.** A tree with at most Δ edges at each node and at least C(Δ)·k nodes can be labelled by **any** finite abelian group G with k elements so that node numbers and edge differences (or edge sums) hit
**any** prescribed evenly spread counts, as long as one evident sum condition holds. In particular every such tree is k-gracious, and A-cordial for every abelian group A with |A| ≤ n/C. No group has to be left out.
Case B (few leaves) is a different and shorter argument than the first version's. First version: [`CONSTANT.md`](../../src/gracious/CONSTANT.md); referee A: [`constant_A.md`](../../tools/meet/referee/constant_A.md).
This file is self-contained apart from two classical theorems. **Status: Proved** (README 46.1). Section 4 was refereed separately: [`gadget.md`](../../tools/meet/referee/gadget.md).

![one node's number changes two edge lengths and nothing else](../../figures/constant_B_gadget.png)

*The gadget of §4* ([script](../../src/figs/constant_B.py)).

## Words
| word | plain meaning | example |
|---|---|---|
| top, bottom | the two colours; every edge joins a top node to a bottom node | a path alternates |
| number, length | the element on a node; top number minus bottom number on an edge (for sums: the two numbers added) | 6 and 1 in Z₈: length 5 |
| flat | counts that differ by at most 1 between the elements | 3, 3, 2, 3 |
| free node, I | a node numbered last: a leaf (case A) or a node with two edges (case B) | |
| merged tree H | T without I; in case B the two neighbours of a free node become one node, which gives them one number | |
| gadget | five nodes in a row v–u₁–m–u₂–w, each with two edges; u₁, u₂ are free and v, m, w are one node of H | the picture |
| piece, shape | a small connected part of H; its shape records everything about each node that the argument uses | |
| copies | 2k pieces of one shape, numbered together | k = 3: six |
| pattern | the number z a free node sees beside it | a free leaf next to 0 has pattern 0 |
| load | how often a number or length is used outside the copies | |

## 0. Statement
G is a finite abelian group, written additively, k = |G| ≥ 2. T is a tree on n nodes with all degrees ≤ Δ (take Δ ≥ 2), coloured top/bottom. A labelling is x : nodes → G. An edge uv, u top, has *difference* x_u − x_v and *sum* x_u + x_v.
Let N : G → counts add to n and M : G → counts add to n − 1, both flat. Write ΣyN for Σ_y N_y·y and ΣlM for Σ_l M_l·l.

**Condition (C).** Sums: ΣlM − ΣyN ∈ gG, where g = gcd over all nodes v of (deg v − 1). Differences: for both ε = ±1, εΣlM − ΣyN ∈ g_ε G, where g_ε = gcd_v (ε·w_v − 1) and w_v = deg v (top), −deg v (bottom).

(C) is necessary: each edge's length is made of its end numbers, so ΣlM = Σ_v w_v x_v (sums: Σ_v deg v·x_v), and ΣyN = Σ_v x_v. Example: the star with three leaves has g = 2 for sums, and in Z₄ two of its four flat choices of M are impossible.

**Theorem.** There is C = C(Δ) such that for every G and every such T with n ≥ C·k, a labelling with node counts N and difference counts M exists iff (C) holds; the same for sums.

**Corollaries.** (1) T is k-gracious: take G = Z_k, N = the counts of 0..n−1 and M = the counts of 1..n−1. Either colouring will do (if x works for one, n−1−x works for the other), so take the one in which the free nodes below are top;
then ε = +1 is the only half of (C) the proof uses, and ΣlM − ΣyN = 0. (2) For sums: T is A-cordial for A = G: take a flat N in which no element is used more often than 0, and M = N with one 0 removed; then ΣlM = ΣyN and M is flat.

**Which case.** L = number of leaves. **Case A:** L ≥ n/20. I = the leaves of the commoner colour among leaves; q = |I| ≥ n/40; δ = 1.
**Case B:** L < n/20. Call m *deep* if all nodes within distance 2 of m (m included) have degree 2. The nodes that are not of degree 2 number at most 2L (there are fewer than L nodes of degree ≥ 3) and their total degree is at most 4L
(Σ_{deg ≥ 3} deg ≤ 3 Σ(deg − 2) ≤ 3L). So at most 2L + 4L + 4L = 10L < n/2 nodes are not deep. Choose deep nodes greedily at pairwise distance ≥ 5: each choice excludes at most 9 deep nodes (near a deep node the tree is a path),
so we get more than n/18; keep the commoner colour among them, at least n/36, the *centres*. For half of the centres m, with m in the path v–u₁–m–u₂–w, make a **gadget** (u₁, u₂ free). For each other centre take one neighbour u as a **single** free node.
These five-node paths are disjoint. I = all free nodes, q ≥ n/40; there are at least n/80 gadgets and n/80 singles; δ = 2.

In both cases **colour so that I is top.** For differences, swapping the colours replaces M_l by M_{−l}; (C) for the new M with ε = +1 is (C) for the old one with ε = −1. So below, ε = +1. No edge joins two nodes of I.

**Merged tree H.** Delete I; in case B give the two neighbours of each free node one common node of H (so a gadget's v, m, w are one node). H is a tree, its degrees are at most Δ (merged nodes have degree 2), its colouring is that of T,
and its edges are the edges of T that miss I. A numbering z of H numbers all nodes outside I; a free node sees one value z, on its neighbour(s): its **pattern**.

**Φ.** A labelling with the wanted counts has ΣlM = Σ_v w_v x_v and Σ_I x = ΣyN − Σ_{rest} x. Every free node has w = δ (sums: degree δ). Hence
ΣlM − δ·ΣyN = Σ_{r ∉ I} (w_r − δ) x_r =: Φ(z) = Σ_{a ∈ H} c_a z_a, c_a = Σ_{r in a} (w_r − δ)  (sums: deg r in place of w_r).
We will number H with **Φ(z) = ΣlM − δ·ΣyN**. Solvability: let g* = gcd of all c_a. Case A: a node of I has w − δ = 0, so g* is also the gcd over all nodes, g₊ (sums: g), and (C) says the right side is in g*G.
Case B: a leaf of T is not merged and has c = −1 or −3 (sums −1); a single's merged node has c = −8 (sums: 0); so g* = 1. In both cases some z solves it. |c_a| ≤ max(Δ + 2, 12).

## 1. Copies that are exactly balanced
**Theorem (M. Hall 1952, Proc. AMS 3, 584–587).** If G is a finite abelian group and c : G → G has Σc = 0, there are permutations α, β of G with α(i) − β(i) = c(i).

**Lemma A.** There are t, b on 2k names such that t, b and t − b each take every element of G exactly twice.
*Proof.* Apply Hall in G × Z₂, of order 2k, with c(g, e) = (g, 0); it sums to (2ΣG, 0) = 0. Take t and b to be the G-parts of α and β. ∎

So give 2k copies of a coloured forest the names, top nodes the number t(name), bottom nodes b(name) (**for sums, −b(name)**, so that a sum is t − b). Each node position and each edge runs through every element exactly twice.

## 2. Reserve, cut, copy
**Reserve.** The c_a take at most 2Δ + 7 distinct nonzero values. For each value taken at least twice put two such nodes in F; for each taken once put that node in E. So |E| + |F| ≤ f := 4Δ + 14.
**Cut.** Root H. From the bottom up, delete a node whenever what still hangs from it, itself included, has more than s nodes. With E and F this deletes a set Z of at most f + n/(s+1) nodes, and every component of H − Z has at most s nodes.
**Shapes.** Record of each component its rooted shape, with each node's colour, c_a, the number of T-nodes it stands for (1; 2 single; 3 gadget), and in case A the number of free leaves on it. There are at most N_s = N_s(Δ, s) shapes.
**Copy.** Of each shape take as many groups of 2k components as possible and number each group by Lemma A. Let W be Z together with the nodes of the fewer than 2k components per shape left over: |W| ≤ f + n/(s+1) + 2k·s·N_s.

With ε₀ := 1/(10⁵ (f+1)(Δ²+3)), s := ⌈2/ε₀⌉ and C ≥ 4sN_s/ε₀: **|W| ≤ 2ε₀n.**
In the groups: each number is used equally often (a node standing for three T-nodes counts three times, position by position), each length equally often, and they add nothing to Φ (a position has one c_a, and Σ_names t = 2ΣG = 0).
Every edge of H outside the groups has an end in W.

## 3. The rest of H, one node at a time
Let λ := ⌈2(f+1)(Δ²+3)|W|/k⌉ + 1. The load of a number counts the T-nodes of W carrying it; the load of a length counts the edges of H with an end in W.
**E first:** by the solvability in §0, g*G = gG + Σ_{a∈E} c_a G where g is the gcd of the values in F (g = 0 if F is empty). Choose the numbers on E so that Φ's right side minus their part lies in gG.
**Then W − (E ∪ F)**, one node a at a time: choose z_a so that no number with load ≥ λ is used and no length with load ≥ λ is made with an already numbered neighbour. There are at most 3|W|/λ full numbers and Δ|W|/λ full lengths,
and a has at most Δ edges, so at most (3 + Δ²)|W|/λ < k values are forbidden. A choice exists, and it keeps (3+Δ²)|W|/λ ≤ k/(2(f+1)).
**Then F.** Every nonzero c_a outside E is a multiple of g (its value is one of F's) and copies add 0, so what remains, Σ_F c_a z_a, is a prescribed element of gG. Take a uniformly random solution. Each z_a, a ∈ F, is uniform on G:
a has a twin a′ ∈ F with the same c, and adding x to z_a while subtracting x from z_{a′} keeps a solution. So each a ∈ F is forbidden with probability ≤ 1/(2(f+1)), and some solution avoids all. (This is counting, not chance.)
Edges inside E ∪ F add at most a constant. **Now H is numbered with the wanted Φ, and every load is at most μ := λ + 2(f+1)(Δ+3).** For C large, μ ≤ n/(1000k).

**What is left for I.** Let A_y, B_l be the node numbers and lengths still wanted. ΣA = q, ΣB = δq, and since N, M are flat, the groups contribute equally and W between 0 and μ:
**A_y = q/k ± (μ+1), B_l = δq/k ± (μ+1).** Each pattern is seen by many free nodes in groups, because each position of a group runs through every element twice: case A, at least (q − Δ|W|)/k ≥ n/(50k) free leaves;
case B, at least (#singles − |W|)/k ≥ n/(100k) singles and (#gadgets − |W|)/k ≥ n/(100k) gadgets with any given z.

## 4. Case B: making every length count even, with gadgets
In case B every free node with neighbours numbered z gets, when numbered y, the length y − z (sums: y + z) **twice**. So the B_l must be even. They need not be; gadgets repair this.

**Using a gadget** with value z, shift h, and lengths l₁, l₂: keep v and w at z, **renumber m to z + h** (sums: z − h), and give u₁, u₂ the numbers y_i = z + l_i (sums: l_i − z). The four edges get the lengths
**l₁, l₁ − h, l₂, l₂ − h**. No other edge of T touches m, u₁ or u₂, so nothing else changes. l₁, l₂, h, z are free choices, as long as a gadget with that z is unused.

**Bookkeeping.** For the unused free nodes I′ put Θ := Σ_l l·B_l − 2(Σ_y y·A_y − Σ_{I′} z) (sums: … + Σ_{I′} z). Now Θ = 0, by the choice of Φ. A direct count shows that one use changes Θ by **4h** for differences and by 0 for sums.
(Differences: B loses lengths adding to 2l₁ + 2l₂ − 2h, ΣyA changes by −y₁ − y₂ − h, Σ_{I′}z by −2z.) So we use shifts with Σh = 0, and later one with 2h = 0.

**The odd lengths.** O := {l : B_l odd}. |O| is even, and Θ = 0 gives Σ_{l∈O} l ≡ Σ l·B_l ∈ 2G. Split O into halves D, D′ and let F : G → G list: every element outside O once, each element of D twice, none of D′.
Then Σ_g (F_g − g) = ΣD − ΣD′ = ΣO − 2ΣD′ =: s₀ ∈ 2G. Pick e with 2e = s₀. Put d_g := F_g − g except d_{g₀} := F_{g₀} − g₀ − s₀, so Σd = 0.
By Hall there are permutations π₁, π₂ with π₂ − π₁ = d. **Use k gadgets**, the g-th with h_g = π₁(g) − π₂(g), l₁ = π₁(g), l₂ = g. Its lengths are π₁(g), π₂(g), g, g + d_g.
Over all g these are three whole copies of G, and F with F_{g₀} replaced by F_{g₀} − s₀. Also Σ_g h_g = 0.
Three copies plus F has odd count exactly on O. So the lengths still odd are exactly the pair {F_{g₀}, F_{g₀} − s₀} (nothing if s₀ = 0).
**Two more gadgets.** One with h = e, l₁ = F_{g₀}, l₂ = F_{g₀} − e: its lengths are F_{g₀}, F_{g₀} − e, F_{g₀} − e, F_{g₀} − s₀, odd exactly on that pair. One with h = −e and l₁ = l₂ arbitrary: all its lengths come in pairs.
Total shift 0, so Θ = 0, and **every B_l is now even.**

**The last gadget.** Let B̂ = B/2 and τ := Σ y·A_y ∓ Σ_{I′}z − Σ l·B̂_l (minus for differences, plus for sums, as in Θ). Θ = 0 says 2τ = 0. Use one gadget with h = τ, lengths l₁ = l, l₂ = l − τ (l arbitrary).
Its lengths are l, l − τ, l − τ, l, so B stays even; and τ changes by −h, to 0. (Differences: ΣyA − Σ_{I′}z changes by −l₁ − l₂ − h = −2l, Σl·B̂ by −2l + τ. Sums: the same two numbers.) Θ stays 0 as 4τ = 0.

**Which gadgets (which z).** The k gadgets are given z one at a time so that none of y₁, y₂, z, (new number of m) has already occurred 9 times in that role: at most 4k/9 < k values are excluded.
The three others take any z. So each A_y moves by at most 60, each B_l by at most 20, each z is asked for at most 12 times, and gadgets are plentiful (§3). ∎

## 5. Finishing (both cases)
Case A: I′ = I, B̂ = B, and τ := ΣyA ∓ Σ_I z − Σ l·B̂ is 0 by Φ. Case B: I′, A, B̂ as just left. In both: Σ A = Σ B̂ = |I′|, τ = 0, A_y and B̂_l are |I|/k ± (μ+70), and every pattern is seen by at least P ≥ n/(50k) nodes of I′.
A free node with pattern z numbered y uses the number y and the length l = y − z (sums: y + z), δ times. So we must hand out pairs (y, l) to the nodes of I′, using y A_y times and l B̂_l times; the node's pattern must be y − l (sums: l − y).

**Excess.** Let σ := min over all A_y, B̂_l (≥ 0), a_y = A_y − σ, b_l = B̂_l − σ. Then Σa = Σb =: d = |I′| − kσ, and all a_y, b_l ≤ β := 2μ + 140.

**Lemma B.** Given d values y (each at most β times) and d tops l (each at most β times), and K − 1 > 2β: the values can be matched to the tops so that no pattern is used more than K times.
*Proof.* Start anyhow. Let pattern z₀ be used more than K times, by the pair p. Call a pattern full if used at least K − 1 times; at most d/(K−1) are. A pair p′ is bad if swapping the values of p and p′ would give a full pattern to either;
at most 2βd/(K−1) < d pairs are bad (p itself is, as its pattern is full). Swap p with a good p′. Each pattern that gains was used at most K − 2 times and gains at most 2; z₀ loses. So Σ max(0, uses − K) falls. ∎

With K = P (as P ≥ 2β + 2) give each excess pair its own node of I′ of the right pattern.
**The rest** is kσ nodes, and their patterns add to 0: the pairs' patterns add to ΣyA − Σl·B̂ (sums: Σl·B̂ − ΣyA), since the parts σ·ΣG cancel, and τ = 0 says this is Σ_{I′}z.
By the Erdős–Ginzburg–Ziv theorem for abelian groups (any 2k − 1 elements of G contain k with sum 0; Erdős, Ginzburg and Ziv 1961; Olson, J. Number Theory 1976, for all finite groups) split them into σ blocks of k with sum 0 each
(the last block is what remains). By Hall, give each block numbers y using every element once with y − z (sums: y + z) using every element once. Each block takes each number once and each length δ times.
So number y is used exactly A_y times on I′ and length l exactly δ·B̂_l = B_l times. **All counts are N and M.** ∎

## 6. Attack on the first version (done first)
By reading; its programs and referee A's were not opened.
* **One omission, in the first text's case B:** a shape has to record which edges of a merged node leave from w, or the constants differ between copies. The brief pointed to it and `CONSTANT.md` has since been repaired; §4 here has no such constants.
* **Otherwise, cyclic statement:** no gap found in Lemma A, the reserve, the cut, or the greedy step. Referee A's three repairs are wording; "linear in k" is the right phrase, not "the order of k is right".
* **It does not carry over to other groups as written.** Its Lemma A is by parity of k (cyclic only). Its case B pairs lengths as {l, l−h} with h ∈ {0, 1} and joins the odd ones along the path 0, 1, …, k−1. In Z₂^d that path does not exist;
 the same idea would need a shift per generator, so d = log₂k kinds of free node, and C would depend on the group, not on Δ alone. §4 here replaces it (no shifts fixed in advance, hence no constants per position to record).
* **An error of my own caught by the bookkeeping:** renumbering m is not free for differences (Θ moves by 4h). Without the gadget with −e the finish fails for differences whenever 4e ≠ 0; the check has that as a control.
* **Which groups resist:** none, among finite abelian groups.

## 7. What is machine-only
Nothing: no step of the proof rests on a computation. C is astronomically large (N_s is exponential in s ≈ 2·10⁵(f+1)(Δ²+3)).
Prior work is as recorded in [`CONSTANT.md`](../../src/gracious/CONSTANT.md) (Müyesser and Pokrovskiy state the cyclic sums case without a written proof); **no search was made for general abelian groups or for the difference version beyond it.**

## Check
[`check_constant_B/run.sh`](check_constant_B/run.sh) (Python, about 90 s, one thread) runs §0–§5 on whole trees and recounts from the definition.
* Lemma A and Hall on all 116 abelian groups of order 2..64; Lemma B from 1200 worst starts at K = 2β + 2.
* **176 of 176** trees: 16 groups (Z₂, Z₃, Z₄, Z₅, Z₆, Z₈, Z₉, Z₁₆, Z₃₁, Z₂², Z₂³, Z₂⁴, Z₂⁵, Z₄×Z₂, Z₃², Z₈×Z₄), 88 differences and 88 sums, 112 case A and 64 case B, 20,000 to 48,000 nodes; paths, subdivided binary trees, spider, caterpillars, binary, random with degree ≤ 3.
* Controls that fail: all copies numbered alike; no parity gadgets; no gadget with −e; no last gadget; and (C) on the star with three leaves (exhaustive).
**What it does not show.** s is 6 or 12, not the text's; the greedy step takes the least-loaded value, not any value below λ; C is never reached, so the inequalities of §2, §3 and §5 rest on the reading. In the whole-tree runs Lemma B never needed a swap (hence its own test).
