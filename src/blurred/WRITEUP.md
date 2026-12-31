# Graceful up to blocks of length C: C of order ln n on the line (31 Dec 2026)

**Later still:** [`EXACT.md`](EXACT.md) gets the same numbers explicitly, with no randomness, and exact counts for C of order ln n.

**Later the same day:** C constant, in [`CONSTANT.md`](CONSTANT.md) (unrefereed), which contains the theorem below.

**Found.** For every Δ and ε there is K such that every tree on n nodes with at most Δ edges at a node has a one-to-one numbering
by 0..n−1 in which **every** block of lengths (jC, (j+1)C], C = ⌈K ln n⌉, holds between (1−ε)C and (1+ε)C edges (the last,
shorter block: its size ± εC). No mod, no long lengths left out, numbers exactly 0..n−1. In particular every block holds between 1 and 2C edges,
which is the brief's weaker form with C growing like ln n. **Status:** argument written here, **unrefereed** (not Proved in the sense of
CLAUDE.md). **Not done:** exactly C edges in every block, and constant C.

![12 nodes, C = 3: every block full, three lengths repeat](../../figures/blurred_c3.png)

*A tree of 12 nodes on the line with exactly 3 edges in each block and 2 in the last; it is not graceful*
([script](../figs/blurred.py)).

## Words

| word | plain meaning | example |
|---|---|---|
| block (of lengths) | the lengths jC+1, …, (j+1)C | C = 3: 4, 5, 6 |
| chunk | a set of exactly s nodes made of a few whole subtrees of what is left of the tree | s = 5: a branch of 3 and a branch of 2 |
| slot | the place of a chunk in the shuffled order | first, second, … |
| low, high | the numbers handed out from 0 upwards, and from n−1 downwards | 0,1,2 and 11,10,9 |
| connecting edge | an edge with its ends in two chunks | |

## 0. The idea

Cut the tree into small chunks. Give the chunks, one after another, numbers from **both ends** of the line: one colour of the chunk
(colour the nodes so that edges join different colours) takes the next low numbers, the other the next high numbers. All edges inside the
chunk in slot k then have length about n − ks: the chunks sweep the lengths from the longest down, about one edge for each length. The long
end, which the brief expected to need hand work, comes free. Only the connecting edges are out of place, there are few, and a random order
of the chunks spreads them.

## 1. Chunks

**Lemma 1.** Let R be a rooted subtree (it contains the root) with more than s nodes, at most Δ children at a node. One can remove exactly s nodes,
as at most q = ⌊Δ ln s⌋ + 1 whole subtrees taken one after another, leaving a subtree with the root.

*Proof.* With k nodes still to take, let v be a deepest node whose subtree has more than k nodes. Its children's subtrees have at most k nodes
each and at least k together, so the largest has m ≥ k/Δ. Remove it; k drops to k − m ≤ k(1 − 1/Δ). After i removals k ≤ s(1 − 1/Δ)^i < s·e^(−i/Δ). ∎

Apply it again and again: N = ⌊n/s⌋ chunks of exactly s nodes (the last one only if n is a multiple of s) and a remainder of t < s nodes with
the root (t = 0 allowed). Each removed subtree hangs from one node that is still there. So **each chunk has at most q connecting edges to chunks
cut later** (or the remainder), every connecting edge is one of these, and a chunk, having at most q parts, has at least s − q edges inside.

## 2. The layout

Put the N chunks into slots 0..N−1 in a uniformly random order; the remainder goes in slot N. Keep P = number of low numbers used and Q = high.
For each slot: give the larger colour class of the chunk to the side that is behind (low if P ≤ Q), the other class to the other side; low takes
P, P+1, …; high takes n−1−Q, n−2−Q, …. This is one-to-one onto 0..n−1. Always |P − Q| ≤ s (a chunk adds a difference of at most s, against
the current sign). At the start of slot k, P + Q = ks, so P, Q ∈ [(ks−s)/2, (ks+s)/2]. Hence **every node in slot k has number z or n−1−z
with z ∈ W_k = [(k−1)s/2, (k+2)s/2)** (for slot N too, as P, Q ≤ (n+s)/2 at the end).

## 3. Edges inside chunks

An edge inside slot k joins a low and a high node: its length is n−1−z−z′ with z, z′ ∈ W_k, so it lies in (n−1−(k+2)s, n−1−(k−1)s].
Let I be a block, of size ℓ (ℓ = C, or less for the last).

* The slots whose whole window lies in I are those with k in an interval of length ℓ/s − 3: at least ℓ/s − 4 slots, each with ≥ s − q inside
  edges, all with length in I.
* The slots whose window meets I number at most ℓ/s + 4, each with ≤ s edges; the remainder has ≤ s.

So the inside edges with length in I number **between (ℓ/s − 4)(s − q) and ℓ + 5s**.

## 4. Connecting edges

Each full chunk A has at most q edges to later ones; call them its 1st, …, q-th. Let F_r be all the r-th ones. In F_r every chunk has at most one
edge to a later chunk, so F_r is a forest with each edge pointing from a child chunk A to its parent B.

Fix I and the slot m of B. If the edge AB has length in I then the slot k of A lies in a set S(m) of at most w = 6C/s + 21 slots: the end in A
has number z or n−1−z, z ∈ W_k; the end in B the same with z′ ∈ W_m. Either the two are on opposite sides, z ∈ n−1−z′−I, an interval of length
under ℓ + 3s/2; or on the same side, z ∈ z′ ± I, two such intervals. A window W_k meets an interval of length under ℓ + 3s/2 for at most
2ℓ/s + 7 values of k. This holds whichever side each chunk was given, so the greedy choice of sides does not matter.

Take h ≤ N/4 edges of F_r, with children A₁, …, A_h. Reveal the slots of the chunks involved, later-cut chunks first, so each parent before its
child. When A_i is revealed at most 2h slots are gone, so its chance of falling in S(slot of B_i) is at most w/(N − 2h) ≤ 2w/N. Hence

  P(at least h edges of F_r have length in I) ≤ (N choose h)·(2w/N)^h ≤ (2ew/h)^h.

## 5. The theorem

Take C = ⌈K ln n⌉, s = ⌈εC/20⌉, h = ⌈εC/(4q)⌉ (ε ≤ 1, K = K(Δ, ε) ≥ 48Δ/ε and large). Then w ≤ 120/ε + 21 is a constant, q ≤ 3Δ ln ln n and
h ≥ εK ln n/(12 Δ ln ln n) for large n, so h ln(h/(2ew)) ≥ εK ln n/(24Δ) ≥ 2 ln n. So (2ew/h)^h ≤ n^(−2), and also ≤ (1/2)^h. The number of pairs (block, r)
is at most (n/C + 1)·q < n, so the union of the bad events has probability below 1: some order of the chunks has at most
h − 1 edges of each F_r in each block, at most εC/4 connecting edges per block in all. With §3, a block holds

  at least ℓ − 4s − qℓ/s ≥ ℓ − εC, and at most ℓ + 5s + εC/4 ≤ ℓ + εC  (s large, q/s → 0).

For the finitely many small n, enlarge K until ⌈K ln n⌉ ≥ n − 1: there is one block, and it is exact. ∎

Δ is used only in Lemma 1. The argument gives a randomised algorithm. The constants are poor: the proof says nothing useful at n = 10^4.

## 6. Checks

[`chunks.py`](chunks.py) runs §1–§2 as written (one random order, no retries) and recounts the blocks from the definition; counts divided by C:

| tree (Δ = 4 unless said) | n | C | s | smallest .. largest |
|---|---|---|---|---|
| random | 100,000 | 2,000 | 50 | 0.939 .. 1.069 |
| random | 200,000 | 5,000 | 100 | 0.966 .. 1.035 |
| complete ternary | 200,000 | 5,000 | 100 | 0.949 .. 1.059 |
| path (Δ = 3 passed) | 20,000 | 2,000 | 40 | 0.981 .. 1.024 |
| caterpillar | 100,000 | 2,000 | 50 | 0.958 .. 1.056 |
| random | 200,000 | 200 | 10 | 0.745 .. 1.310 |

## 7. Coarse test: exact blocks by search

[`search.cpp`](search.cpp): random trees with at most 4 edges at a node; start from a random numbering; swap the numbers of two nodes whenever
the sum of squared block errors does not go up; one thread, recounted from the definition. "Long end first" means: grow a subtree from one node
that takes the lengths n−1, n−2, … one each (greedy), freeze it, then search on the rest.

| n | long end first (share of lengths) | C reached exactly | not reached |
|---|---|---|---|
| 1,000 | no | 20 (13 s), 30 (2 s) | 1, 3, 5, 10 after 50–80 s: a few blocks off by 1 |
| 1,000 | 15% | **1, that is graceful**, 4 of 7 seeds in 7–22 s; 3 and 10 (seed 2) | 1 on 3 seeds after 60 s: 2 blocks off |
| 10,000 | no | | 30, 100 after 70 s |
| 10,000 | 15% | 30 (28 s) | 10 after 70 s: 4 blocks off |
| 10,000 | 30% | 10 (36 s, 75 s) | 3 (481 s, seed 3); seed 2 after 150 s: 4 blocks off |
| 10,000 | 45% | **3** (233 s) | |
| 10,000 | 60% / 75% | | 1 after 2400 s: 2 / 4 blocks off |

What is left wrong without the hand-placed long end sits mostly in the top tenth of the lengths (19 of 38 at n = 1,000, C = 1; 14 of 32 at
n = 10,000, C = 30). So for the search the long end is the obstacle, as the brief expected, and a simple greedy cure removes most of it. These are
single random trees, not a claim about all trees. The runs with C = 1 are finds of graceful labellings, each checked by the recount.

## 8. Where it stops

* **Exact counts.** §5 leaves each block off by up to εC, from two sources: the windows of width 3s, and the random connecting edges. Making
  every count exactly C needs a repair step that moves εC edges per block without spoiling the others: free leaves or the five-node gadget of
  [`constant_B`](../../notes/proofs/constant_B_30dec.md) §4, but on the line, where a free node can only reach lengths near its neighbour's.
  Not attempted.
* **Constant C.** The only place ln n enters is §4: about n/C blocks, each with a load of connecting edges of constant mean (for s = εC/20),
  and a union bound. Inside edges (§3) are fine for any large constant C. A constant C therefore needs an order of the chunks with every block's
  load of connecting edges at most εC, not merely on average: a second level of chunks, a local lemma, or balanced copies. A plain local lemma does
  not apply, since the outermost choices touch every block.
* **Unbounded degree** is not treated (Lemma 1 takes q = Δ ln s parts).

## 9. Prior work (one hour; what was seen)

[Adamaszek, Allen, Grosu, Hladký, "Almost all trees are almost graceful"](https://arxiv.org/abs/1608.01577) (search summary and earlier notes,
not reread): all lengths **distinct**, but numbers up to (1+γ)n, degree O(n/log n). [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331)
(abstract): numbers exactly n, at least (1−ε)n distinct lengths, all large trees; that does not control how the lengths are spread over blocks.
Neither contains nor is contained in §5. A statement counting edges per block of lengths was not found in two web searches or in our notes.
The method (cut into small pieces, place at random, union or concentration bound) is the usual one for such embeddings.

## 10. Run

```sh
cd src/blurred
python3 chunks.py 200000 4 5000 100 random        # section 6; about a minute
g++ -O3 -march=native -o search search.cpp
./search 1000 4 1 60 3 0 0.15                     # n D C seconds seed temperature long-end-share
python3 ../figs/blurred.py                        # the figure (matplotlib)
```
