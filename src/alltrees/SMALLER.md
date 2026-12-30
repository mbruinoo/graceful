# How early do the exceptions stop? Count one leaf per parent (30 Dec 2026)

**Status of everything here: first version, unrefereed.** A = any abelian group with k ≥ 2 elements, a product of g cyclic groups. L = ln(32k⁴), W₀ = max(4·10⁵·L, 400·g·ln(16gk⁴)). (The second term matters only for enormous k.)

**Theorem 1.** Every tree with at least **W₀·k nodes that are not leaves** is A-cordial, and for A = Z_k also k-gracious. No condition on leaves or degrees, however large the tree.

**Theorem 2.** Every tree with at least (W₀·k + 4)·k nodes is A-cordial (A = Z_k: also k-gracious). So the size is of order **k²·ln k**, where [README 46.0](../../README.md#460-all-large-trees-with-no-condition) has k³·ln k.
The constant is worse: it wins only for k above roughly a thousand. It has not been squeezed.

So a smallest tree that fails has fewer than about k·ln k inner nodes (times a constant), whatever its number of leaves.

**Where the old loss was.** The leaves were asked to supply every *pattern* (the number beside a free leaf), and all leaves at one node have the same pattern; hence a bound on the leaves at a node, then rounds of taking leaves off, then "all inner nodes 0".
But the leaves not used for the small corrections are numbered in blocks of k by Hall's theorem, which takes any patterns. So **only one leaf per parent is needed as supply**, and the size of a bunch never matters.

## Words
| word | meaning | example |
|---|---|---|
| inner node, core | a node that is not a leaf; the inner nodes form a tree R with i nodes | a path of 5 nodes has i = 3 |
| bearer | an inner node with at least one leaf; b of them | |
| number, value | the element on a node; on an edge x(a) + x(b) (sums) or top − bottom (differences) | |
| pattern z | what a free node sees: a free node numbered y makes the value y − z | |
| top leaf, bottom leaf | differences only: the colour of the leaf in the two-colouring | |
| block | k leaves of one colour whose patterns add to 0; Hall numbers them with every y once and every value once | |

Tools, all as in [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md) §2 (Proved): Erdős–Ginzburg–Ziv, Hall 1952, the swap lemma, Chernoff and Bernstein. N\*, M\* (the counts aimed at) as in its §1, with σ(N\*) = σ(M\*) =: S, where σ(N) = Σ N_a·a. σ_A = sum of all elements of A; 2σ_A = 0.

## Proof of Theorem 1
w := i/k ≥ W₀. A block uses every number once and every value once (for a bottom leaf the value is −(y − z), still each once), so **blocks do not disturb flatness**. For sums there are no colours: read "one class of leaves, all top".

### Case A: b > i/20
Call top the colour of the leaves of the commoner colour of bearer, and let J be one top leaf at each of those bearers: q = |J| ≥ b/2 > i/40, **with different parents**.
Let E be a set of (number of bottom leaves mod k) bottom leaves. Number R and E independently and uniformly. All other leaves are free; the free bottom leaves, a multiple of k of them, will be blocks.
* **Conditions.** (C1) The patterns of the free bottom leaves add to 0. (C2) The patterns of all top leaves add to σ(N) − σ(M), where N, M are what is still wanted from the top leaves after R, E and the bottom blocks.
 Both are linear in the numbers on R ∪ E with no constant term (σ(N\*) = σ(M\*); the blocks cancel as 2σ_A = 0). So **they hold together with probability at least 1/k²**.
* **Supply.** n_z = number of bearers of J with pattern z is binomial with mean q/k ≥ w/40: all n_z ≥ w/80, except with probability k·e^{−w/320}.
* **Flatness.** R ∪ E is a tree with at most i + k nodes, so node numbers and edge values are independent and uniform. With Δ = √(2.3·w·L) ≤ 0.0025·w, all N_y and M_l are within Δ + 2 of q_t/k, where q_t ≥ q is the number of top leaves, except with probability 4k·e^{−L} (Bernstein).

The failures add to less than 1/k², so some numbering has all of this. **Finish:** s = least of all N_y, M_l (positive); excess a_y = N_y − s, b_l = M_l − s, at most 2Δ + 4, with Σa = Σb = q_t − ks.
Match the excess y with the excess l by the swap lemma so that no difference y − l occurs more than 4Δ + 10 ≤ w/80 times, and give each pair (y, l) its own leaf of J with pattern y − l; number it y. Its value is l.
The top leaves left are ks, and their patterns add to (all top patterns) − σ(a) + σ(b) = (all top patterns) − σ(N) + σ(M) = 0 by (C2). Cut them into blocks by Erdős–Ginzburg–Ziv and number by Hall; the same for the bottom leaves by (C1). All counts are N\*, M\*. ∎

### Case B: b ≤ i/20
Now the core has long bare paths, and the free nodes of §6 of `short_B` are there. Call a node of R **good** if it and its two neighbours are inner nodes of degree 2 in R and are not bearers.
Let X be the bearers and the nodes of degree ≥ 3 in R; every leaf of R is a bearer, so |X| ≤ 2b, and the degrees in X add to at most 5b. So at most 7b ≤ 7i/20 nodes are not good. The good nodes lie on fewer than 2b runs, in which the colours alternate, so each colour has at least (13i/20 − 2b)/2 ≥ 11i/40 of them.
Take a leaf w₀ and let top be its colour. Choosing greedily gives **q = ⌈i/11⌉ good top nodes with disjoint closed neighbourhoods**: the free nodes I, with two neighbours each.
Divide I into classes as in `short_B` §6, but with each n_j (j = 1, …, g) the least multiple of k that is ≥ q/(4g); then **Σ n_j·e_j = 0** and n₀ ≥ q/2. Merge the two neighbours of each u ∈ I (the second gets the pattern of the first plus e_j).
Let E be a set of top leaves, containing w₀, and E′ a set of bottom leaves, of sizes < 2k or = 2k, such that the other top and the other bottom leaves each number a multiple of 2k. Number the merged tree, E and E′ independently and uniformly.
* **Conditions.** (C1), (C1′): the patterns of the free leaves of each colour add to 0 (linear, no constant). (C2): 2·Σ_I z = 2σ(N) − σ(M), N and M being what is wanted from I after everything else (the sum condition of `short_B` §6, using Σn_je_j = 0).
 **The three can be met together:** put 0 on every node of the merged tree and of E ∪ E′ except w₀; then (C1), (C1′) hold, and the number y on w₀ enters 2σ(N) − σ(M) with coefficient −1, through −2y from the node and +y from its edge (leaf blocks cancel, being even in number), and appears nowhere else.
 So an affine system in three elements of A has a solution, and **holds with probability at least 1/k³**.
* **Flatness, patterns.** As `short_B` §6 step 1 with W read as w: the core has at most i + 4k nodes and q merged pairs, so with Δ = √(3·w·L) all N_y are within Δ + 1 of q/k and all M_l within Δ + 1 of 2q/k except with probability 4k·e^{−L};
 all n_{z,0} ≥ w/25 and all n_{z,j} ≥ w/(88g) ≥ 13, except with probability less than 1/(16k³) as w ≥ W₀.

The failures add to less than 1/k³. **Finish:** `short_B` §6 steps 2–6 word for word, on I: they use the flatness, the pattern counts (3.5Δ + 5.5 + 12g ≤ w/25) and the sum condition, and nothing else. Then the free leaves are blocks, by (C1), (C1′). ∎

## Proof of Theorem 2
If i ≥ W₀·k, Theorem 1. If not, i ≤ n/k − 3, and "0 on every inner node" works ([`alltrees_B_30dec.md`](../../notes/proofs/alltrees_B_30dec.md) §2, both lemmas; Proved). ∎

## It runs
`python3 check_inner.py` (cyclic groups): 180 whole trees, k = 2, 3, 4, 5, 6, 8, sums and differences, path, binary and random cores of 2,500 to 5,500 nodes with bunches of all sizes, k − 1 everywhere, one giant, a few huge, a few small; 156 in case A, 24 in case B. All recounted from the definition. With the condition on the rest broken, 12 of 12 fail.
The cores are far smaller than the theorem asks, so this tests the construction, not the constants. It uses any number of gadgets rather than exactly ⌈i/11⌉, and does not run groups with several factors (that part is `short_B`'s, checked there).

## What is left, and why not k·ln k
The trees not covered have **fewer than W₀·k inner nodes and fewer than about i·k nodes**, so fewer than k leaves per inner node on average. The method needs every one of the k patterns, so it cannot say anything when the core has fewer than k nodes:
for instance a core of √k nodes with bunches of all different sizes below k. That is where this method stops. It is not a counterexample to anything (when the core is a path it is a caterpillar, graceful, hence k-gracious).
Improving Theorem 2 to k·ln k needs a second idea for small cores with small bunches.

## Coarse scan (step 2 of the brief)
`scan_small.cpp`: plain swapping search, k = 16, 32, 64, 101, n = 2k to 20k, four bad-looking families, sums and differences. *Expected: always finishes.* **Wrong for this search:** all finish at k = 16, n ≤ 80, but only 2 of 8 at k = 101, n = 1010 and 2020.
This says the search is weak, not that labellings are missing: brooms and the path families are caterpillars, so graceful and k-gracious, and the star of bunches has diameter 4 (graceful: Hrnčiar and Haviar 2001, not re-read here).

**Prior work:** not searched beyond the hits named in the paper brief.

## Small cores (fewer than k inner nodes): an hour's look. Not proved
**Distinct small values on the core** are the wrong choice: the patterns then sit in a short interval, and the excess must be matched at short range. **Random values** on the core work better.
*Why one can expect it.* Take every leaf as free (sums; all but the excess go into Hall blocks, so no leaf is left over). What has to be found is a matching of the excess numbers y with the excess values l, with y − l among the core's patterns, pattern z used at most as often as there are leaves with it.
With the flat part taken a little low, every value has about the same excess Δ (of order ln k). The patterns are random elements with weights, and once the capped weights Σ min(t_r, k) are at least C·k·ln k,
the graph "y — l whenever y − l is a pattern" is an expander (Alon–Roichman, weighted by Bernstein), so a *fractional* matching with all the right totals exists.
**The missing step** is a whole-number one: three families of exact or capped totals at once (y, l, pattern). Iterative rounding that breaks each cap by a bounded amount looks able to do it; not checked. The difference version has not been looked at.

*If that holds:* every tree with Σ min(leaves at r, k) ≥ C·k·ln k would be A-cordial, so for all trees of order k·ln k, apart from those whose leaves are crowded on a few nodes.

*Run* (`check_smallcore.py`, sums in Z_k, whole trees recounted, the matching found by plain swapping): for k = 31, 61, 101 and cores of 8 to 40 nodes, bunches of about k/2 or of any size below k, **3 of 3 in every case**, down to a core of 8 nodes for k = 101.
It fails, 0 of 3, only for a core of 8 where every other node has a single leaf (four usable patterns).
