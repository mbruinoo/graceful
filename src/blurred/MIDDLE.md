# The last part: one last stage up to the middle, and the theorem (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_last_part.md) · continues [`SCALES.md`](SCALES.md), [`STAGE.md`](STAGE.md), [`CORNER.md`](CORNER.md) · **AA** = [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md), **SW** = [`switches_B`](../../notes/proofs/switches_B_31dec.md) · check [`middle_check.py`](middle_check.py) ([output](middle_check.out)), picture [`middle.py`](../figs/middle.py)

## 0. What was found

> **Theorem A⁺ (unrefereed).** *For all Δ and all δ > 0 there is n₀ such that every tree with n ≥ n₀ nodes, all degrees at most Δ and at least δn leaves is graceful.*

It rests on CORNER (the start), STAGE (Lemma S, up to places of order N/200) and this page. **CORNER and STAGE have each been passed by a referee, with small changes that are made; this page has not been read. So this is not a Proved result.** For example it would cover, for each Δ and up to finitely many exceptions, all trees with degrees at most Δ and no node of degree 2 (more than half of the nodes are then leaves), and all trees with degrees at most Δ whose bare paths have at most C nodes.

**The last part is one stage, with one law.** Two things make it easy.

1. *From places N/200 on the widths may stay constant.* A band of constant width up to the middle uses every number exactly once, also where the two ends meet. And there the troublesome sum mode dies: a number near the middle is both low and high.
2. *The finish is used as a black box.* A small random set of leaves, numbers and lengths in the interior is kept back. The random matching takes care of the rest up to a few left-overs; each left-over is covered by two elements kept back; and what then is left of these is matched exactly by Theorem 1 of SW. So the finish never sees the front, the longest lengths or the share λ.

![a graceful tree of 40 nodes and its linear diagram; a few leaves kept for the end in orange](../../figures/middle.png)

*A real graceful tree with 40 nodes. Blue: the longest lengths, used in earlier stages. Green: the last stage. Orange: a few leaves in the interior, matched last. (Random search; the labelling is re-checked. It illustrates the order, not the proportions.)*

**Words.** *Reserve*: the sets A_R (waiting leaves), Y_R (numbers), D_R (lengths) kept back for SW. *Loose*: a much smaller second set of waiting leaves and numbers, for left-over long lengths only. *Last node q*: a node of even degree that is placed at the very end, to get the parity right. Others as in STAGE.

## 1. The plan, and the constants

Let j be the first stage with s = s_j ≥ N/200; Lemma S has been used for all earlier stages, and we have a state at the start of stage j. (Origin at the corner, as in CORNER §1. The path of the start has a constant number of nodes, so write N for the length of place 0, and low x ∈ [0, N], high t = N−(its distance); place z has the length N−z.) Free are: the numbers of stages ≥ j, all places z ≥ s, up to at most Cn^(1−4a₀) elements used in advance (all below 4s) or as short lengths (all ≤ 4s). About n^(1−4a₀) kept leaves of stage j−1 still wait. (This is what Lemma S hands on, see [referee C](../../tools/meet/referee/stage_C.md).) *All that is not placed yet belongs to one last stage.*

s₊ = (1+κ)s, w = εs₊: a constant share of N. Let N* = [q₀, N−q₀] with q₀ = 0.6s be the **interior**, n* its size: all numbers in it are free, up to those used in advance.

*Constants.* Those of STAGE first (λ, η, ε, κ, …, a₀, c₄). ε is chosen small enough for Lemma 6 too; this depends on λ and η only. Then **c**, tiny against a₀ and c₄, and P_F = n^c (this is the P of SW; its proofs use only upper bounds on c, see AA §5). τ = n^(−c/200) for the reserve, τ₁ = n^(−30c) for the loose sets.

## 2. The law of the last stage

**Lemma 6 (the ideal law).** *Let f(t) = Σ_{i≥j}U(t/s_i) be the share of free numbers at distance t from an end. There are c with μ ≤ c/f ≤ 1−μ on f > 0, i(z) with μ ≤ i ≤ 1−μ, and bounded kernels K_I, K_L on pairs of numbers with the sums*

> inner ends 2c, parents rc (r = λ/(1−λ)), leaves f−c, at place z inner edges i(z), leaf edges 1−i(z), z ∈ [s, N),

*such that all kernels are ≥ μ on the core: pairs low x, high t, both at least 4ω·s above the lower end of f > 0, |x−t| ≤ 1.8εz for z ≤ s₊, ≤ 1.8w after; and each number has a set of measure ≥ μn of core partners with kernels ≥ μ.*

*Proof.* *The constant band.* For z ≥ s₊ put at place z edges from low z/2+ξ to high z/2−ξ, ξ uniform on [−w, w], with share 1−λ inner edges and λ leaf edges, either side the parent's with probability ½. Let Φ(t) = P(t−ξ ≥ s₊/2). Then low ends at distance t have density 2(1−λ)Φ(t) for inner edges, λΦ(t) for parents and λΦ(t) for leaves, as long as z = 2(t−ξ) < N. *In the middle:* the number at N/2+d is reached as a low end for ξ ≥ d and as a high end for ξ ≥ −d; P(ξ ≥ d)+P(ξ ≥ −d) = 1. **So in the middle too each number is used exactly once,** with inner share 1−λ. No shift h is needed.

*The junction.* For z ∈ [s, s₊) take the law of SCALES Proposition 1 (offsets growing with z, shift h). In the units of STAGE §1 (numbers s(½+εu)) both laws have the same limit as ε → 0. So the two together use each number with share f up to an error C_λε, plus the exchange +ηq at the soft edge, which the stage before has made (STAGE Lemma 1(b)). These errors live in the block u ≤ 8. Now repeat (c), (d), (e) of STAGE Lemma 1 in the **block** of the places [s, (1+κ)²s): c = c*+½ηq+τ₁·(slope) and i = 1−λ+τ₂·(slope), slopes on the block only and with count 0, both sums right; the lower outer zone filled up by hand; the rest β, of size C_λ(η+ε), zero at the outer numbers and outside the block, orthogonal to the modes of the block. The numbers of the total are as many as the places, since both laws and the exchange respect the counts. Lemma 2 of STAGE on the block, with constants of the limit picture, removes β at the cost C_λ(η+ε) in the kernels on the core. There they are ≥ μ_λ in sum. At the *upper* end of the block nothing has to be positive for the block alone: the numbers there have the edges of the constant band. ∎

**Lemma 7 (in the last stage only the counts are modes).** *Take the core pairs with random sets as in STAGE (T), at most e₀n numbers and places missing. If 𝓠(f) is the quadratic form of STAGE §2, now for functions (F, g) with F(x)+F(y)+g(|x−y|) for inner edges, and (F, G, g) with F(parent)+G(leaf)+g(length) for leaf edges, then f is constant on each part, with sum 0, up to squared differences ≤ C𝓠(f). C depends on ε.*

*Proof.* The argument of STAGE Lemma 2 in squares, chained through the whole band (O(1/ε²) squares, a constant), gives for leaf edges with low parent: F ≈ ax+b₁, G ≈ −ay+b₂, g ≈ aℓ−b₁−b₂ (as x−y+ℓ = 0), and for those with high parent: F ≈ a′x+b₃, G ≈ −a′y+b₄, g ≈ −a′ℓ−b₃−b₄. The lengths are the same, so a′ ≈ −a. In an interval around N/2 of length w/2 a number is parent both as a low and as a high end. There F has slope a and a′, so a ≈ 0; and then b₁ ≈ b₃, b₂ ≈ b₄. Inner edges in the same way with F = G. ∎

*Checked* ([output](middle_check.out)): for bands up to the middle exactly 1 zero mode (inner) and 2 (leaf), for N = 120, 240, 360, with the next eigenvalue steady at 2·10^(−5); for bands stopped before the middle 3 and 4. (Expected before the run.) *A second run, on the law itself, is inconclusive:* on grids of 400 to 900 numbers, without the exchange at the soft edge, the least kernel after correction was positive for (ε, λ) = (0.03, 0.3) and (at N = 400 only) (0.05, 0.3), negative for (0.03, 0.2) and for (0.05, 0.3) at N = 700. The lemma needs the exchange and ε small against λ and η, and these sizes test neither.

**Lemma 8 (the exact law).** *There is e₀ > 0 such that for large n: let X and Z be sets of numbers and lengths that arise from the typical free ones by taking away or adding at most e₀n elements, p₀ ≥ 0 a function on X with p₀ ≤ e₀, and m, M, n_L whole numbers within e₀n of the ideal ones, |X| = m+n_L, |Z| = M+n_L. Then there are c, i and J_I (symmetric), J_L ≥ 0 with*

> Σc = m, Σ_yJ_I(x, y) = (2M/m)c(x), Σ_yJ_L(x→y) = ((n_L+Σp₀)/m)c(x)−p₀(x), Σ_xJ_L(x→y) = 1−c(y), at each length ℓ ∈ Z inner edges i, leaf edges 1−i,

*and with the bounds of STAGE Lemma 3.* *Proof.* As there. By Lemma 7 only the counts have to be right, and they are; no steering. ∎

## 3. What is kept back

*At the very beginning* (with the coins of STAGE):
* Y_R: each number x ∈ N* with probability τg(x)/n*, g(x) = number of y ≠ x in N* with |x−y| ≤ n*/2; D_R: each length ℓ ≤ n*/2 with probability τ·2(n*−ℓ)/n*. *These are the probabilities of SW Theorem 2 for the interval N*.*
* Y₁ (loose): each other number whose stage is j or later, with probability τ₁. (Numbers of earlier stages are not touched.)

These elements are left out of X and Z; they are not dedicated to any stage. (They are at most 2τn, and with elements used in advance among them we lose Cn^(1−4a₀).) The numbers of elements |Y_R| and |D_R| have the same mean, as Σg(x) = Σ2(n*−ℓ).

*In the tree.* **The last node q.** If all nodes that are not leaves have odd degree, nothing is needed. Otherwise fix a node q of even degree (so it is not a leaf) **at the beginning of the whole construction**, and keep q and its neighbours back: they are taken out of the order of CORNER §4 (at most Δ+1 nodes, so nothing changes there: at most Δ² more parts and open edges; Lemma 5 is applied to the rest) and come in the last stage.
*Waiting leaves:* leaves chosen at random such that they are the share λ of the edges of this stage; the neighbour must not be an end node, nor q. *After* the inner nodes are placed, a waiting leaf whose parent is on x throws a coin: it goes into A_R with probability p_R(x) = τg(x)/(n*·r′c(x)) if x ∈ N*, and else into the loose set A₁ with probability τ₁; r′c(x) is the expected number of waiting leaves on x, r′ = (number of waiting leaves)/m. So "p₀" in Lemma 8 is r′c·P(leaf is not in the main part) ≤ 2τ. All other waiting leaves are **main** leaves.

*The counts.* X = free numbers without Y_R, Y₁ and those of end nodes; Z = free lengths without D_R and those of edges at end nodes. |X| = m+n_L and |Z| = M+n_L are made exact by putting at most n^(1−a₀/2) elements aside as left-overs. (Nodes and numbers, edges and lengths agree in total, up to the components; there are C√n of these, and the n^(1/2+2γ) pieces.)

## 4. Placing the inner nodes

End nodes as in STAGE 4.1 (now L = n^(1/2−γ), the parcel is the whole rest of the tree): at most n^(1/2+2γ), with the neighbours of q among them, but not q. Each gets a number y ∈ [N/4, 3N/4], free, such that its lengths to neighbours already placed are free and different. They are at most 3N/4, so below N−s. Each step has cn choices, and all steps before spoil o(n).

The pieces as in STAGE 4.2 with Lemma 8, and these differences:
* Edges to end nodes use lengths *that are due*: factor ι(|y−g|) as in AA. The normalisers with (g), (g, g′) are side tests; at the start they are between ν and C, because for g ∈ [N/4, 3N/4] a positive share of the partners y of any x has |y−g| in Z. By "near nodes are few" nothing more is needed.
* The walk is on all numbers, not from end to end. Lemma 4 holds with the same proof: two steps lead from x to every free x′ with |x−x′| ≤ ωs, also across N/2, so a constant number of double steps reaches everything. (Its constants depend on ε, like all others.)
* Core tests are now Σcι/m, the row sums and the lengths. Side tests: those of STAGE, and the tests (R), (K) of §5, all with V(x) = waiting leaves on x (expected part included), as in AA 4.3. They have at most 90 factors.

Result: all pieces are placed; (S1) for the main part is 1±n^(−c₃); all side tests stay within n^(−c₃) of their value at the start. Then the coins of the waiting leaves are thrown; by McDiarmid all tests stay as they are up to n^(−1/4).

## 5. Matching, left-overs, finish

**1. The main part.** Theorem EGJ as in STAGE 4.3: the main leaves are matched to X and Z, up to at most n^(1−c₄) slots, numbers and lengths. With those put aside in §3: at most 2n^(1−c₄), if c₄ ≤ a₀/2. (Otherwise read min(c₄, a₀/2) for c₄.)

**2. Long lengths left over,** ℓ > 0.9n*, place z ∈ [s, 0.12N]: take a loose leaf from A₁ with parent on x and a loose number y ∈ Y₁ with |x−y| = ℓ. *Test (K):* for each such ℓ the number of these pairs is at least ντ₁²n = νn^(1−60c). (At the start: a count of pairs of free numbers at distance ℓ, with c(x) ≥ μ. By Lemma 6 each place has a positive share of core pairs.) As 60c < c₄, there is always a choice.

**3. Everything else left over,** and all loose leaves and numbers that were not used, and the kept leaves of stage j−1 that still wait: at most Cn^(1−30c) elements. Cover each by two elements of the reserve:
* a slot on x: y ∈ Y_R with |x−y| ∈ D_R; a number y: a leaf of A_R on x with |x−y| ∈ D_R; a length ℓ ≤ 0.9n*: a leaf of A_R on x and x±ℓ ∈ Y_R.

*Test (R0):* at least ντ²n choices each. (Each x ∈ [0, N] has at least n*/4 numbers of N* within n*/2: x may lie outside N*, but by at most q₀.) The steps before spoil at most Cn^(1−30c), which is less.

**4. The last node.** If there is a q: its neighbours are on g₁, …, g_k ∈ [N/4, 3N/4], k = deg q. Give it a number y ∈ Y_R ∩ [3N/8, 5N/8] *of a parity that we choose* with all |y−g_i| ∈ D_R. The lengths are at most 3N/8 < n*/2, and different unless 2y = g_i+g_i′. Choices: at least ντ^(Δ+1)n for each parity (typical, for all g_i).

**5. The rest.** Every node without a number is now a leaf of A_R with its parent placed; every edge without a length is its edge. So **the numbers of slots A, free numbers Y ⊂ Y_R and free lengths D ⊂ D_R are equal.** *Parity.* The numbers 0, …, N and the lengths 1, …, N have the same sum, so as in AA 4.8

> ΣA+ΣY+ΣD ≡ Σ(1+deg v)·(number of v) over all placed nodes v  (mod 2).

If all inner degrees are odd this is even (deg 1 included). Otherwise the parity of q's number has weight 1+deg q, which is odd; we chose it so that the sum is even. (Numbers and lengths here are the true ones, 0 to N, with the old nodes included.) Moving N* to [0, n*−1] changes ΣA+ΣY by 2q₀|A|: still even.

**6. SW Theorem 1** applies to A, Y, D on N*, with P_F, and with H all triples present and the weights of SW Theorem 2, w = n*²/(τ²g(a)g(y)G(ℓ)), G(ℓ) = 2(n*−ℓ). Its conditions are the tests (R):

* *(S1).* For a slot a: a sum over Y_R and D_R only, equal to 1±n^(−1/3) by the coins of the beginning (SW §6). For a number y: Σ_x (leaves of A_R on x)·w·1[|x−y| ∈ D_R]. Its value at the start is Σ_x r′c(x)p_R(x)w·1[…] = Σ_x(τg(x)/n*)·w·1[…], *the same sum as in SW §6*, so 1±n^(−1/3). For a length in the same way. The placing changes it by n^(−c₃), elements used in advance by n^(−a₀)/τ², and steps 2–4 by at most n^(−30c)·C/τ² ≤ n^(−29c). All this is below P_F^(−10) = n^(−10c).
* *(S2), (S3), (S4).* SW §6 gives for each count a constant share of parameters for which all candidates are *in range*. Here a slot value x in range carries V(x)p_R(x) in place of the probability τg(x)/n*. So at the start each count is at least (τ/3)^82·(constant)·n, or n²: at least 2n/P_F, 2n²/P_F. It is a side test (V ≤ Δ, up to 82 factors). Steps 2–4 cost at most n^(1−29c), n^(2−29c).
* At most Δ ≤ P_F leaves are at one number; 1/(P_Fn*) ≤ w ≤ P_F/n*.

**So A can be matched to Y with lengths exactly D.** All numbers 0, …, N and all lengths 1, …, N are used once. *With CORNER and STAGE this proves Theorem A⁺.* ∎

## 6. The whole proof on one page

| part of the line | who does it | what is exact there |
|---|---|---|
| the ends | a path with many branch nodes, numbered back and forth (CORNER 2, 3) | all places and numbers, by hand |
| the corner | old open edges with far numbers; early numbers with far partners (CORNER 3) | the same |
| places s₀ to N/200 | O(log n) stages (STAGE), each: law, inner nodes, matching, left-overs pushed inwards | all places and numbers of the stage |
| from N/200 to the middle | one stage (this page): law, inner nodes, matching, left-overs into the reserve | – |
| the reserve | SW Theorem 1 | everything |

*Where leaves in plenty are used:* every stage needs a share λ of leaves. *Where bounded degree is used:* pieces, ρ^(Δ+1) and τ^(Δ+1), near nodes. n₀ is not computed, and is astronomically large.

## 7. For the referee: what to attack

1. **Lemma 6, the junction:** that repairing only the block is enough, and the order λ, η, ε. The upper end of the block has no outer zone; is every number there in the core of the constant band?
2. **Step 6, (S1):** that the leaves of A_R may be thinned after the placing, so that the sums are those of SW Theorem 2. (The *sets* are not independent here; only the tests are used, and SW Theorem 1 asks for nothing else.)
3. **The black box:** SW Theorem 1 with a c smaller than 10^(−6) (AA §5 says why this is allowed).
4. **q:** that keeping it back from the beginning disturbs nothing in CORNER and STAGE.
5. **Counts in §3 and §5.5:** open edges, kept leaves of stage j−1, components.
6. Is Lemma S used O(log n) times with one set of coins? (STAGE 4.5.)

*STAGE and CORNER now say* that the reserve, the loose numbers and q with its neighbours are kept back from the beginning.

**Method and credit.** Nothing here is a new method: the law and its correction as in STAGE, random placing after Adamaszek, Allen, Grosu, Hladký, matching by Ehard, Glock, Joos, the exact finish of SW with Montgomery's graph. *Nearest results known to us:* AA (almost every tree), and Adamaszek, Allen, Grosu, Hladký (nearly graceful labellings for bounded degree, with a few numbers more than nodes).
