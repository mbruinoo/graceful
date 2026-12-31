# Nearly graceful for every tree (brief notes/briefs/2026-12-31_every_tree_error.md)

**Theorem (unrefereed; 31 Dec 2026).** Every tree on n nodes, whatever its degrees, can be numbered by 0..n−1,
one-to-one, so that for every k **the k-th shortest edge has length between k − E and k + E, where E = 17√n + 22.**
The proof is one page, by hand, and the numbering is built in linear time.

So the lengths of every tree can be made to fill 1..n−1 evenly: every block of C consecutive lengths holds C ± 2E
edges. A graceful labelling is E = 0.

**Expected, written before any program was run:** this statement, with 22h + 3|S| in place of E; no violation in the
program; stars and spiders far below the bound. All three held.

![](../../figures/every_tree.png)

## Idea

Cut the tree into small pieces. Give a piece two places on the line, mirror images of each other, and put one colour
of the piece in each. All of its edges then have about the same length: the distance between the two places. The
pieces near the middle make the short edges, the pieces near the ends the long ones, and the window of pieces
around the middle that is t numbers wide holds about t nodes, so about t edges of length up to t. Nothing about the
shape of a piece or the degrees inside it is used.

## Proof

Error: e(t) = (number of edges longer than t) − (n − 1 − t). With L(t) = number of edges of length at most t,
e(t) = t − L(t), and |e(t)| ≤ E for all t gives the statement about the k-th shortest edge.
If n is so small that E ≥ n there is nothing to prove.

**Cutting.** Let h = ⌈√n / 3⌉. Root the tree and go from the leaves up: whenever the part of a node's subtree not yet
cut away has more than h nodes, put that node in S and cut its subtree away. Then σ = |S| ≤ n/(h+1) (each node of S
takes at least h + 1 nodes with it), every component of T − S (a *piece*) has at most h nodes, and σ ≥ 1.

Call the pieces C₁..C_k, with s_i nodes; M = Σ s_i = n − σ and m = M/k, so 1 ≤ m ≤ h. In each piece choose one node
r_i joined to S, and let p_i be the number of nodes of the piece in r_i's colour, q_i in the other (p_i + q_i = s_i).
Write p̄, q̄ for the averages (p̄ + q̄ = m).

**Order.** By the Steinitz lemma in the plane (Steinitz 1913; the constant 2 for every norm: Grinberg and Sevastyanov
1980), the vectors (p_i − p̄, q_i − q̄), which add to zero and have largest coordinate at most h, can be ordered so
that every partial sum has both coordinates within 2h of zero. Number the pieces in that order: P_j = p_1+…+p_j is
within 2h of j·p̄, and Q_j within 2h of j·q̄.

**Numbering.** S gets 0..σ−1. Then come blocks 1..k. **Block j holds the p-colour of piece j and the q-colour of
piece k+1−j.** So piece i has its p-nodes in block i and its q-nodes in block k+1−i. Block j starts at σ + B_{j−1},
where B_j = P_j + Q_k − Q_{k−j}; by the order, **B_j is within 4h of j·m**. A block has at most 2h nodes.

**Where the edges are.** There are three kinds.

1. *Inside piece i* (s_i − 1 edges). The two ends lie in blocks i and k+1−i, so the length is within 9h of
   m·|k+1−2i|. (If i = k+1−i both ends are in one block.)
2. *The chosen edge from S to r_i* (one for each piece). r_i is in block i and the other end in 0..σ−1, so the length
   lies between (i−1)m − 4h and i·m + 4h + σ.
3. *All other edges:* (n−1) − (M−k) − k = σ − 1 of them.

**Counting.**

*Kind 1.* Let I(u) = { i : m·|k+1−2i| ≤ u }. It is a run of consecutive i's, symmetric under i → k+1−i, say
I(u) = {a, …, k+1−a}, and its size w differs from u/m by at most 1 when 0 ≤ u ≤ M. The pieces in it have
Σ s_i = (P_{k+1−a} − P_{a−1}) + (Q_{k+1−a} − Q_{a−1}), which is within 8h of w·m, and so Σ (s_i − 1) is within 8h of
w(m − 1), hence within 9h of u(m − 1)/m. The number of kind-1 edges of length ≤ t lies between the counts for
u = t − 9h and u = t + 9h. So it is within 18h + σ of t(m−1)/m (the σ covers t > M, where all are counted).

*Kind 2.* At least the i with i·m + 4h + σ ≤ t are counted, at most those with (i−1)m − 4h ≤ t. Since m ≥ 1 the
count is within 4h + σ + 1 of t/m (and at most σ below it when all k are counted and t > M).

*Kind 3.* Between 0 and σ − 1.

Adding, t(m−1)/m + t/m = t, so **|L(t) − t| ≤ (18h + σ) + (4h + σ + 1) + (σ − 1) = 22h + 3σ.**
With h = ⌈√n/3⌉ and σ ≤ n/h ≤ 3√n this is at most 22(√n/3 + 1) + 9√n < 17√n + 22. ∎

## Consequences

- **A node with many branches** (the brief's first case): if every branch at one node has at most h nodes, take S =
  that node; then |e| ≤ 22h + 3, whatever the branches look like, equal or not.
- Against the spider with k legs of 2 nodes, where every low/high numbering has error ≥ (k−2)/6
  ([BOUNDED_ERROR.md](BOUNDED_ERROR.md)): this numbering has largest error 1 there. The numbers cross the middle
  because a piece's two colours swap sides between the first and second half of the order.
- With at most Δ edges at a node, README section 47 (error of order Δ log n) is stronger while Δ is below about
  √n / log n. This theorem is what is left when Δ is large.

## Checks

`python3 every.py 1000000` (output in `every.out`): 40 trees, n = 10³..10⁶ (path, star, spider, complete binary,
random attachment, preferential attachment, uniformly random labelled, star of stars, path of spiders, one node of
degree n/10 with random branches). For each: the numbering is one-to-one; **every edge of kinds 1 and 2 lies in the
interval used in the proof**; |e| ≤ 22h + 3σ. The largest error seen was 3.14·√n (path, n = 10⁶). The program orders
the pieces greedily, not by the Steinitz algorithm, and asserts that the drift stayed within 2h.

**Coarse search** (`flat.cpp`, swaps of any two numbers when `ANY=1`, 45 s each): spiders with legs of 1 to 6 nodes
and a node of degree n/10 with random branches reach largest error 1 at n = 201 and 2001; the all-legs-2 spider only
5 and 15 in that time (it is graceful). Without crossing, mixed legs stop at 40 at n = 2001.

## What it is, next to the literature

[Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) prove that every large tree has a numbering with at
least (1−ε)n **distinct** lengths. The theorem here does not give distinct lengths (lengths repeat inside a stretch);
it gives **even counting, with the explicit rate √n**, by an elementary construction. Two searches turned up no
statement of this form; the paper itself was not reread for one. Rosa and Širáň 1995 show that low/high labellings alone give about 5/7 of the lengths distinct, and cannot give all
but o(n) of them on every tree; here the numbers cross the middle. Mirrored copies are the classical way to label k
copies of one rooted tree (Stanton and Zarnke 1973; Koh, Rogers and Tan 1980); here the pieces are all different
and only their colour counts matter.

## Attack points for a referee

1. The Steinitz step: the norm is the largest coordinate and the constant is 2 (the dimension).
2. The size of I(u) (parity of k + 1) and the two clipped ranges, t < 9h and t > M.
3. Kind-3 count: every piece has exactly one chosen edge; the rest of the edges at S are of kind 3.

## Open

- **Below √n.** The √n is the trade between piece size h (error h) and the number of cut nodes n/h (their edges are
  uncontrolled). A better exponent needs the edges at S placed as well. Not attempted beyond that observation.
- Counts to distinct lengths: does a randomised version give (1−o(1))n distinct lengths?

## Words

| word | plain meaning | example |
|---|---|---|
| error e(t) | edges longer than t, minus how many there should be | path 0–2–1: 0 for every t |
| piece | what is left of the tree after removing about √n cut nodes | the six coloured branches in the figure |
| block j | the stretch of numbers shared by piece j and piece k+1−j | numbers 1–2 in the figure |
| mirror positions | block i and block k+1−i | first and last, second and second-last |
