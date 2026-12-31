# Bounded error (brief notes/briefs/2026-12-31_bounded_error.md)

**Results.** (1) *Unlimited degree, a clear obstacle:* for the spider with k legs of 2 nodes, **every low/high
numbering has largest error at least (k − 2)/6**, linear in the number of nodes; the same spider has a graceful
numbering whose numbers cross the middle. Unrefereed; matches the computer exactly. (2) *Bounded degree:*
**Observation:** after repairs, staying low/high, the largest error is 1 in every tree tried, up to 131,071 nodes. A bound c(Δ) is
**not proved** here. (3) A short stacking lemma that gives error O(Δ log n) in a few lines.

**Expected, written before the measurements** (after one 40 s run at two sizes): |e| stays at 1 or 2 for bounded
degree and stacking pieces should prove it (it did not); the spiders need about k/6 and this can be proved (it can).

![](../../figures/bounded_error.png)

Error: e(t) = (number of edges longer than t) − (n − 1 − t). A numbering is low/high if every number on one colour
of the tree is smaller than every number on the other.

## 1. The spider needs linear error in every low/high numbering

**Theorem.** Let T have a centre c and legs c − aᵢ − bᵢ, i = 1..k. In a low/high numbering with |e(t)| ≤ E for
all t: k ≤ 6E + 2.

*Proof.* Replacing every number z by n − 1 − z keeps all lengths, so let c and the bᵢ use 0..k and the aᵢ use
k+1..2k; let c = x and y = k − x. The k edges at c have lengths exactly k+1−x, …, 2k−x, once each. The other k
edges aᵢbᵢ match the highs to the lows other than x. Write N′(t) for the number of them longer than t.

*x ≤ 3E+1.* Put m = x − E (nothing to do if m ≤ 0). For t ≥ 2k − x no edge at c is longer than t, so
N′(t) ≥ 2k − t − E. Taking t = 2k − E − j for j = 1..m shows that the j-th longest aᵢbᵢ has length at least
2k − E − j + 1. So the m longest sum to at least m(2k − E + 1) − m(m+1)/2. Their highs are distinct numbers at most
2k, their lows distinct numbers at least 0, so their lengths sum to at most m(2k + 1 − m). Comparing: m ≤ 2E + 1.

*y ≤ 3E+1.* Put m = y − E. For t ≤ y all k edges at c are longer than t, so N′(t) ≤ k − t + E: at least t − E of
the edges aᵢbᵢ have length ≤ t. So the j-th shortest has length at most j + E, and the m shortest sum to at most
m(m+1)/2 + mE. Their highs are distinct numbers at least k+1, their lows distinct numbers at most k, so their
lengths sum to at least m². Comparing: m ≤ 2E + 1. ∎

**Graceful numbering of the same spider** (numbers cross the middle): c = 0, aᵢ = 2k − 2i + 2, bᵢ = 2i − 1. The
edges at c have the even lengths 2..2k. The other lengths are |2k − 4i + 3|, which run through 1, 3, …, 2k−1
once each. (Spiders with legs of 2 nodes being graceful is classical; that the one with 3 such legs has no
α-labelling is Rosa's.)

**Checks** (`python3 spider2.py`): exact minimum over all low/high numberings equals max(0, ⌈(k−2)/6⌉) for
k = 2..7; the search reaches the same value at k = 13, 20, 25, 31, 50, 62, 80, 101, 200 (also 85 at k = 511 and
683 at k = 4095); the graceful numbering is checked to k = 2000.

**What it says about the earlier results** (all of it about low/high numberings only; this spider is graceful, so in
general it needs no error at all).
- Exact blocks in a low/high numbering give |e(t)| < 3C/2 with EXACT.md's proviso on the last block (|e(t)| < C
  without it), so C > (k − 2)/9 (resp. (k − 2)/6) for this spider: a low/high method needs blocks that grow with Δ.
- A bound c(Δ) on max |e| **over low/high numberings** satisfies c(Δ) ≥ (Δ − 2)/6.
- A method with bounded error for **all** trees must sometimes cross the middle.

**Prior work on the same spider.** Rosa and Širáň, J. Graph Theory 19 (1995) 201–215 (Proposition 3, Theorems 7
and 8, Corollary 9): in a low/high ("bipartite") labelling of this spider, n = 2k edges, at most ⌊(5n+4)/6⌋ lengths
are distinct. That is the precedent for "this spider is linearly far from an α-labelling"; the bound on max |e(t)|
is a different quantity and does not follow from theirs.

## 2. Bounded degree: measurements (Observation)

Start from the depth-first low/high numbering, then swap the numbers of two nodes of one colour whenever Σ e(t)²
does not rise (`flat.cpp`; `./flat n shape seconds seed`). One run each, 60–70 s on one thread.

| shape | n | largest \|e\|: depth-first → after | share of t with e ≠ 0 |
|---|---|---|---|
| complete binary | 100,001 / 131,071 | 7 / 8 → **1** | 4–5 % |
| random, max degree 3 | 100,001 (two seeds) | 6 / 7 → **1** | 6 % |
| random, max degree 4 / 10 | 100,001 | 8 → **1** | 5 % |
| random attachment, degrees to about 15 | 30,001 | 7 → **1** | 4 % |
| binary with a path of 2 nodes under each node | 100,001 | 8 → **1** | 5 % |
| path of nodes with six legs of 2 | 100,001 | 3 → **1** | 4 % |

The random trees are random attachment (depth about log n). These are low/high numberings, so where 0 is reached the
tree has an α-labelling; some bounded-degree trees have none, so **among low/high numberings |e| ≤ 1 is the most one
could ask**. A bound of 1 cannot hold there for every Δ (section 1 forces (Δ−2)/6), so the table's trees are the easy
ones: the guess for low/high numberings is c(Δ) of order Δ.

## 3. Stacking lemma

Let T be A and B joined by one edge uv, and give A and B low/high numberings with errors e_A, e_B. Put all of B's
numbers between A's low and high numbers (B complemented first, z → |B|−1−z, if v's colour requires it). Then T is
low/high and

    e_A(t−|B|) ≤ e_T(t) ≤ e_A(t−|B|) + 1   (t ≥ |B|),        e_B(t) − 1 ≤ e_T(t) ≤ e_B(t)   (t < |B|).

*Proof.* A's lengths all grow by |B|, B's do not change, and the one new edge is longer than t or not. ∎
The construction is Lemma 1 of Rosa and Širáň 1995 (Kotzig's joining, 1973, with no condition on u and v); what is
added here is only the bookkeeping of e(t): the price is at most 1.
(`python3 stack.py`: 3000 random joins.)

So E(tree) ≤ max(E(A), E(B)) + 1. Every tree with at most Δ edges at a node has an edge leaving at most
(1 − 1/Δ)n + 1 nodes on each side, hence **error O(Δ log n)** (in five lines; weaker than the bound of reader B for EXACT.md).

**Where one attempt stopped.** The loss of 1 sits on the interval between the new edge's length and |B|. It vanishes
when the length is |B|, that is, when u is as far below A's middle as v is below B's top. Taking u at A's middle and v
at B's extreme, and carrying those two nodes through the recursion, did not work with balanced cuts. That is a remark
about one attempt, not an obstacle.

## Words

| word | plain meaning | example |
|---|---|---|
| error e(t) | edges longer than t, minus how many there should be | path 0–2–1: lengths 2, 1: e(t) = 0 for every t |
| low/high | one colour of the tree gets all the small numbers | the left drawing above |
| numbers cross the middle | not low/high | the middle drawing above |
| repairs | swaps of two numbers that do not raise the sum of squared errors | `flat.cpp` |

## Open

- c(Δ) for bounded degree: **not proved**. The measurements suggest it exists; the moves of EXACT.md section 3 work only at scales
  well above the cut (order log n), so they cannot by themselves go below it.
- Unlimited degree with numbers crossing the middle: error O(√n) is now in [EVERY_TREE.md](EVERY_TREE.md)
  (unrefereed).
