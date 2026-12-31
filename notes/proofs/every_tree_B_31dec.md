# Every tree can be numbered so that the k-th shortest edge has length within 4√n of k (reader B, 31 Dec 2026)

**Theorem.** Let T be any tree on n nodes. Its nodes can be numbered 0, 1, …, n−1, each number used once, so that for every k = 1, …, n−1

  **the k-th shortest edge has length between k − 4√n and k + 4√n.**

(The *length* of an edge is the difference of the numbers at its two ends. For large n the proof gives √(10n) + 3 < 3.17√n + 3 in place of 4√n.)

The graceful tree conjecture says that the k-th length can be made exactly k. Here nothing is assumed about the tree: not its size, not how many
edges meet at a node. The proof is by hand, cites nothing, and is a linear-time recipe.

**Reader B's check:** passed. [`EVERY_TREE.md`](../../src/blurred/EVERY_TREE.md), with 17√n + 22, is correct: no gap in the proof (§4). It lacks one
sentence on the literature (§5), and its "linear time" is not shown. The idea, cutting into small pieces and mirrored places, is its writer's. New here: filling the numbers from both ends
inwards, which makes the ordering lemma (Steinitz) unnecessary and brings the constant from 17 to √10. Verdict formed without referee A's page. No status is set here.

![A tree of 21 nodes cut into six pieces, and its linear diagram](../../figures/every_tree_B.png)

*A real case ([script](../../src/figs/every_tree_B.py), numbered by the check program): the k-th shortest edge has length within 2 of k.*

## 1. The recipe

**Cut.** Fix a whole number h with 1 ≤ h < n. Root the tree and go up from the leaves; whenever the part of a node's subtree that is not yet cut away has more than h
nodes, make that node a **cut node** and cut that part away. Let σ be the number of cut nodes. Each takes at least h+1 nodes with it, so
1 ≤ σ ≤ n/(h+1). What is left when the cut nodes are removed falls into connected **pieces** of at most h nodes. Say there are k pieces, with
M = n − σ nodes together, and let **m = M/k** be their average size; 1 ≤ m ≤ h.

Every piece is joined to a cut node. Choose one such edge for each piece, the **chosen edge**, and call its end in the piece the **contact**.

**Order.** Put the pieces in a row so that for every i the first i pieces have between im − (m−1) and im + (h−m) nodes.
*Possible:* if the pieces so far have at most im nodes, take next a piece of size at least m; otherwise one of size less than m. One is left each time, because
the sizes still to come average at least m in the first case and less than m in the second. ∎

**Number.** The cut nodes get 0, …, σ−1. Then take the pieces in order. Colour the nodes of a piece in two colours, so that each edge joins both; one colour takes the
next free numbers at the left end, the other the next free numbers at the right end. It remains to say which colour goes left.
Take the pieces in pairs: first and second, third and fourth, …. **In one piece of the pair the contact goes left, in the other it goes right.** That leaves two
possibilities. They change (numbers used at the left) − (numbers used at the right) by opposite amounts, of size at most 2h; choose the one that does not
push this difference further from 0. So after every pair the difference is at most 2h in size. If k is odd, the last piece goes in either way.

**Consequence.** Let L_j, R_j be the numbers used by the first j pairs at the left and at the right. L_j + R_j is the size of the first 2j pieces, within h−1 of 2jm, and
|L_j − R_j| ≤ 2h. So

  **L_j and R_j are both within g = (3h−1)/2 of jm.**  (1)

## 2. Counting the edges longer than t

Fix t with 0 ≤ t ≤ n−1. Let N(t) be the number of edges longer than t, and x = M − t. A graceful numbering has n−1−t = x + σ − 1 edges longer than t. We compare.

**(a) Edges inside pieces: N₁.** Let A_i be the size of the first i pieces. When piece i goes in, M − A_{i−1} numbers are still free, in one stretch, and afterwards M − A_i.
Its edges join the two ends of that stretch, so their lengths are from M − A_i + 1 to M − A_{i−1} − 1. Let x ≥ 0 and let I be the largest i with A_i ≤ x. Then all edges of
pieces 1..I are longer than t, those of piece I+1 may be, and no later ones. So N₁ is at least A_I − I and, if I < k, at most A_{I+1} − (I+1).
By the order, i lies between (A_i − h + m)/m and (A_i + m − 1)/m; also x − h + 1 ≤ A_I and A_{I+1} ≤ x + h. Hence

  x − x/m − h(1 − 1/m) ≤ N₁ ≤ x − x/m + h − 1.  (2)

(If I = k then t = 0 and N₁ = M − k = x − x/m. If x < 0 then N₁ = 0.)

**(b) Chosen edges: N₂.** *Idea: the contacts that went left give the lengths up to about n/2, evenly, those that went right the lengths above.*
Let κ be the number of pairs. In pair j, the chosen edge

* of the contact that went left has length from L_{j−1} + 1 to L_j + σ − 1;
* of the contact that went right has length from M − R_j + 1 to M − R_{j−1} + σ − 1.

Let H be the number of the second kind longer than t, and G the number of the first kind **not** longer than t. Then N₂ is H + κ − G, plus at most 1 for an unpaired last piece.
By (1), counting the j that are certainly in and those that can be in:

  min(κ, (x−g)/m − 1) ≤ H ≤ min(κ, (x+σ+g)/m + 1),  min(κ, (t−σ−g)/m − 1) ≤ G ≤ min(κ, (t+g)/m + 1).

Recall x + t = M = km and k − 1 ≤ 2κ ≤ k.

*Upper bound.* Let a = (x+σ+g)/m + 1; it is positive since x ≥ 1 − σ. If κ ≤ (t−σ−g)/m − 1 then G = κ, and H + κ − G = H ≤ a. Otherwise
H + κ − G ≤ κ + κ − (t−σ−g)/m + 1 ≤ k − t/m + (σ+g)/m + 1 = a.
*Lower bound.* Let b = (x−g)/m − 1. If b ≤ κ then H + κ − G ≥ H ≥ b. Otherwise H = κ, and H + κ − G ≥ 2κ − (t+g)/m − 1 ≥ b − 1. Hence

  (x − g)/m − 2 ≤ N₂ ≤ (x + g + σ)/m + 2.  (3)

**(c) All other edges: N₃.** There are (n−1) − (M−k) − k = σ − 1 of them, so 0 ≤ N₃ ≤ σ − 1. We know nothing more about them.

**Sum.** Let e(t) = N(t) − (x + σ − 1). For x ≥ 0 add (2), (3) and (c); **the terms x/m cancel**. As m ≥ 1 and g = (3h−1)/2,

  e(t) ≤ h + 1 + (g+σ)/m ≤ (5h+1)/2 + σ,

  e(t) ≥ −h(1 − 1/m) − g/m − 1 − σ ≥ −(3h+1)/2 − σ.

For x < 0 (so −x ≤ σ−1 and N₁ = 0): e(t) ≤ (x+g+σ)/m + 2 − x ≤ g + σ + 2 ≤ (5h+1)/2 + σ, and e(t) ≥ −(x+σ−1) > −σ. So for every t

  **−(3h+1)/2 − σ ≤ e(t) ≤ (5h+1)/2 + σ.**  (4)

## 3. End of the proof

Exactly t − e(t) edges have length at most t.
(4) bounds e by the numbers E⁺ = (5h+1)/2 + σ above and E⁻ = (3h+1)/2 + σ below, and e is a whole number, so E⁺ and E⁻ may be rounded down to whole numbers. If k + E⁺ ≤ n−1, at least
k edges have length ≤ k + E⁺; if not, k + E⁺ is above every length. If k − E⁻ ≥ 2, then at most (k − E⁻ − 1) + E⁻ = k − 1 edges have length ≤ k − E⁻ − 1; if not, k − E⁻ is at most 1. So

  **k − E⁻ ≤ (length of the k-th shortest edge) ≤ k + E⁺.**

Take for h the least whole number with 5h² ≥ 2n. Then h < √(2n/5) + 1 and σ < n/h ≤ √(5n/2), so E⁻ ≤ E⁺ < ½√(10n) + 3 + ½√(10n) = √(10n) + 3. This is at most 4√n when
n ≥ 13. For n ≤ 12 there is nothing to prove: a length and k both lie between 1 and n−1, so they differ by at most n − 2 < 4√n. ∎

**Consequences.**

* *Even filling.* Every stretch of C consecutive lengths holds C edges up to an error E⁺ + E⁻ < 5.7√n + 5.
* *One node with many branches.* If all branches at some node have at most h nodes, make it the only cut node: the k-th length is within (5h+3)/2 of k, for any n, whatever the branches look like.

## 4. Check of the original page, and of this one

**[`EVERY_TREE.md`](../../src/blurred/EVERY_TREE.md), line by line: no gap.** Its three attack points: (1) the ordering lemma is used correctly (largest-coordinate norm, dimension 2, constant 2);
(2) the run I(u) has u/m ± 1 members for either parity of k+1, and the clipped ranges t < 9h and t > M stay inside the stated error; (3) each piece has exactly one chosen edge, so σ − 1 edges remain.
22h + 3σ < 17√n + 22 is right. Both ends t = 0 and t = n−1 are right (e = 0 there).

[Referee A](../../tools/meet/referee/every_A.md), read after this page was written and pushed, agrees on the proof and on the literature sentence, and found what I had missed: the original's "linear time" is not shown,
since the Steinitz ordering is polynomial, not linear, and the greedy order in its program is not proved to stay within 2h. The order in §1 here is linear. A also notes that 17√n + 22 says nothing for n ≤ 335; 4√n says something from n = 20 on.

**This page.** [`fill.py`](check_every_B/fill.py), written from §1 alone ([output](check_every_B/fill.out)). **No step of the proof rests on it.**

| what | result |
|---|---|
| all rooted trees on 2 to 13 nodes (20,298), **every** h from 1 to n−1: the numbering is one-to-one, the order, (1)'s difference, every interval for an edge length in (a) and (b), and (4) | 230,683 numberings, all hold |
| eleven families to 1,000,000 nodes, among them stars of h nodes with both colourings, mixed with single leaves | (4) holds; the largest error was 1.58√n (the path) |
| leaving a step out, 100,000 nodes: largest pieces first; no choice of left and right | error 24,875 and 6,249: the bound breaks, so both steps are needed |

## 5. Prior work

* **Distinct lengths already give an even count, without a rate.** If a numbering of n nodes misses μ of the lengths 1..n−1, then |e(t)| ≤ μ for every t (at most μ lengths up to t, and at most μ above it, are missing).
  So the theorem of [Letzter, Pokrovskiy and Williams](https://arxiv.org/abs/2511.11331), at least (1−ε)n distinct lengths for every tree with n > n₀(ε), implies "the k-th length is within εn of k" for large n.
  In that respect theirs is the stronger kind of statement: we say nothing on distinct lengths. **What is added here is the size of the error, 4√n in place of εn, for every n, by a one-page construction.**
  Their proof fixes ε before n and gives no rate. It too removes a few nodes and works with small pieces (their Lemma 4.1); it then groups equal pieces and uses random matchings, on which the lengths are distinct. It does not count edges per stretch of lengths.
* [Rosa and Širáň 1995](https://doi.org/10.1002/jgt.3190190207): at least 5/7 of the lengths distinct on every tree, hence in the same way an error of at most about 2n/7. The question of many distinct lengths is due to Erdős, Hell and Winkler (*Bandwidth versus bandsize*, 1989; not read, quoted in the paper above).
* [Adamaszek, Allen, Grosu and Hladký](https://arxiv.org/abs/1608.01577): for large n and at most ηn/log n edges at a node, all lengths distinct with numbers up to (1+γ)n. They place the pieces at random in complementary intervals, close in spirit to the mirrored places here.
* With at most Δ edges at a node, [the k-th length lies between k and k + (Δ−2)log_{Δ−1} n + 1](exact_blocks_B_31dec.md). That is better while Δ is below about √n / log n.
* Mirrored places for equal branches at one node: Stanton and Zarnke 1973; Koh, Rogers and Tan 1980 (notebook's record).
* Searched on the web (uniform or even distribution of edge lengths, discrepancy, "almost graceful", gracesize, linear arrangements, Steinitz with tree pieces): no statement of this form with a rate was found.
  Read for this page: the first of these papers (introduction, §§2–4, the end of §5 and start of §6; the rest by word search), the third by word search.

## 6. What stops at √n

Only (c): σ − 1 edges about which nothing is known, against pieces of h ≈ n/σ nodes. In most of the runs the largest error is about σ itself. *A lead, not checked:* let the order and the left/right choice also balance the
**second** edge from a piece to a cut node, so that these edges are spread like the chosen ones. The edges between two cut nodes, and the σ numbers the cut nodes take up when the pieces are tiny, would then be what is left.

## Words

| word | plain meaning | in the figure |
|---|---|---|
| length of an edge | difference of the numbers at its ends | the edge 6–18 has length 12 |
| cut node | a node removed so that small pieces are left | the two black nodes, 0 and 1 |
| piece | a connected part left over, at most h nodes | six, one colour each; h = 4 |
| chosen edge, contact | one edge from each piece to a cut node; its end in the piece | dashed, coloured; for the green piece 0–18, contact 18 |
| pair | two pieces next to each other in the order, one with its contact left, the other right | brown (contact 2, left) and red (contact 19, right) |
| error e(t) | edges longer than t, minus the n−1−t a graceful numbering has | between −2 and 0 |
