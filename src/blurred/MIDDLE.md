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

**Words.** *Reserve*: the sets A_R (waiting leaves), Y_R (numbers), D_R (lengths) kept back for SW. *Loose*: much smaller second sets A₁, Y₁, D₁ of waiting leaves, numbers and lengths, about equally large; they serve left-over long lengths and are then covered by the reserve. *Last node q*: a node of even degree, the last node placed that is not a leaf; it sets the parity right. Others as in STAGE.

## 1. The plan, and the constants

Let j be the first stage with s = s_j ≥ N/200; Lemma S has been used for all earlier stages, and we have a state at the start of stage j. (Origin at the corner, as in CORNER §1. The path of the start has a constant number of nodes, so write N for the length of place 0, and low x ∈ [0, N], high t = N−(its distance); place z has the length N−z.) Free are: the numbers of stages ≥ j, all places z ≥ s, up to at most Cn^(1−4a₀) elements used in advance (all below 4s) or as short lengths (all ≤ 4s). About n^(1−4a₀) kept leaves of stage j−1 still wait. (This is what Lemma S hands on, see [referee C](../../tools/meet/referee/stage_C.md).) *All that is not placed yet belongs to one last stage.*

s₊ = (1+κ)s, w = εs₊: a constant share of N. Let N* = [q₀, N−q₀] with q₀ = 0.6s be the **interior**, n* its size: all numbers in it are free, up to those used in advance.

*Constants.* Those of STAGE first (λ, η, ε, κ, …, a₀, c₄). ε is chosen small enough for Lemma 6 too; this depends on λ and η only. Then **c**, tiny against a₀ and c₄, and P_F = n^c (this is the P of SW; its proofs use only upper bounds on c, see AA §5). τ = n^(−c/200) for the reserve, τ₁ = n^(−30c) for the loose sets.

## 2. The law of the last stage

**Lemma 6 (the ideal law).** *Let f(t) = Σ_{i≥j}U(t/s_i) be the share of free numbers at distance t from an end. There are c with μ ≤ c/f ≤ 1−μ on f > 0, i(z) with μ ≤ i ≤ 1−μ, and bounded kernels K_I, K_L on pairs of numbers with the sums*

> inner ends 2c, parents rc (r = λ/(1−λ)), leaves f−c, at place z inner edges i(z), leaf edges 1−i(z), z ∈ [s, N),

*such that all kernels are ≥ μ on the core: pairs low x, high t, both at least 4ω·s above the lower end of f > 0, |x−t| ≤ 1.8εz for z ≤ s₊, ≤ 1.8w after; and each number has a set of measure ≥ μn of core partners with kernels ≥ μ.*

*Proof.* *The constant band.* For z ≥ s₊ put at place z edges from low z/2+ξ to high z/2−ξ, ξ uniform on [−w, w], with share 1−λ inner edges and λ leaf edges, either side the parent's with probability ½. Let Φ(t) = P(t−ξ ≥ s₊/2). Then low ends at distance t have density 2(1−λ)Φ(t) for inner edges, λΦ(t) for parents and λΦ(t) for leaves, as long as z = 2(t−ξ) < N. *In the middle:* the number at N/2+d is reached as a low end for ξ ≥ d and as a high end for ξ ≥ −d; P(ξ ≥ d)+P(ξ ≥ −d) = 1. **So in the middle too each number is used exactly once,** with inner share 1−λ. No shift h is needed.

*The junction.* For z ∈ [s, s₊) take the law of SCALES Proposition 1 (offsets growing with z, shift h). In the units of STAGE §1 (numbers s(½+εu)) both laws have the same limit as ε → 0. So the two together use each number with share f up to an error C_λε, plus the exchange +ηq at the soft edge, which the stage before has made (STAGE Lemma 1(b)). These errors live on numbers u ≤ 8.

*The block core* (named after referee M1, [report](../../tools/meet/referee/middle_A1.md)): the core pairs (x, t) with both numbers at u ≤ 8.5 and place at v < 16, v as in STAGE §1, z = s(1+εv). Every core number and every place of the block has a share of partners in it: a number at u = 8.5 those from 6.7 to 7.5, a place just below v = 16 the pairs with both numbers between 7.5 and 8.5. So Lemma 2 of STAGE holds on it, with constants of the limit picture. (The full set of places up to (1+κ)²s would not do: numbers at its very top have next to no partners in it.)

Now repeat (c), (d), (e) of STAGE Lemma 1. Put c = c*+½ηq+τ₁·(slope on the numbers u ≤ 8.5) and i = 1−λ+τ₂·(slope on the places v < 16), both slopes with count 0 and zero elsewhere, so that both sums are right. Fill up the lower outer zone by hand. The rest β has size C_λ(η+ε), is zero at the outer numbers, at u > 8.5 and at v ≥ 16, and is orthogonal to the modes of the block core. (The numbers used are as many as the places, since both laws and the exchange respect the counts.) So Lemma 2 removes β at the cost C_λ(η+ε) in the kernels on the block core. There the kernels of the two laws together are ≥ μ_λ, and they stay positive as ε is small against η and λ, and η against λ. Numbers at u > 8.5 keep the edges of the constant band. ∎

*M1's program* did this for the block with the exchange: at ε = 0.001 the least kernel on the core stays at least 0.58 of its value before, for λ from 1/16 to 0.3 and η up to λ/10.

**Lemma 7 (in the last stage only the counts are modes).** *Take the core pairs with random sets as in STAGE (T), at most e₀n numbers and places missing. If 𝓠(f) is the quadratic form of STAGE §2, now for functions (F, g) with F(x)+F(y)+g(|x−y|) for inner edges, and (F, G, g) with F(parent)+G(leaf)+g(length) for leaf edges, then f is constant on each part, with sum 0, up to squared differences ≤ C𝓠(f). C depends on ε.*

*Proof.* The argument of STAGE Lemma 2 in squares, chained through the whole band (O(1/ε²) squares, a constant), gives for leaf edges with low parent: F ≈ ax+b₁, G ≈ −ay+b₂, g ≈ aℓ−b₁−b₂ (as x−y+ℓ = 0), and for those with high parent: F ≈ a′x+b₃, G ≈ −a′y+b₄, g ≈ −a′ℓ−b₃−b₄. The lengths are the same, so a′ ≈ −a. In an interval around N/2 of length w/2 a number is parent both as a low and as a high end. There F has slope a and a′, so a ≈ 0; and then b₁ ≈ b₃, b₂ ≈ b₄. Inner edges in the same way with F = G. ∎

*Checked* ([output](middle_check.out)): for bands up to the middle exactly 1 zero mode (inner) and 2 (leaf), for N = 120, 240, 360, with the next eigenvalue steady at 2·10^(−5); for bands stopped before the middle 3 and 4. (Expected before the run.) *A second run, on the law itself, is inconclusive:* on grids of 400 to 900 numbers, without the exchange at the soft edge, the least kernel after correction was positive for (ε, λ) = (0.03, 0.3) and (at N = 400 only) (0.05, 0.3), negative for (0.03, 0.2) and for (0.05, 0.3) at N = 700. These ε are far above the range of the lemma; M1's program, above, is the better test.

**Lemma 8 (the exact law).** *There is e₀ > 0 such that for large n: let X and Z be sets of numbers and lengths that arise from the typical free ones by taking away or adding at most e₀n elements, p₀ ≥ 0 a function on X with p₀ ≤ e₀, and m, M, n_L whole numbers within e₀n of the ideal ones, |X| = m+n_L, |Z| = M+n_L. Then there are c, i and J_I (symmetric), J_L ≥ 0 with*

> Σc = m, Σ_yJ_I(x, y) = (2M/m)c(x), Σ_yJ_L(x→y) = ((n_L+Σp₀)/m)c(x)−p₀(x), Σ_xJ_L(x→y) = 1−c(y), at each length ℓ ∈ Z inner edges i, leaf edges 1−i,

*and with the bounds of STAGE Lemma 3.* *Proof.* As there. By Lemma 7 only the counts have to be right, and they are; no steering. ∎

## 3. What is kept back

*(Second version of §§3–5, after referee M2, [report](../../tools/meet/referee/middle_A2.md): the count now uses three loose sets, and q gets its number before the reserve is used for anything else.)* Besides §1: c ≤ min(a₀, c₄)/(1000(Δ+1)).

*At the very beginning,* by independent coins thrown together with those of STAGE:
* **reserve:** Y_R: each number x ∈ N* with probability τg(x)/n*, g(x) = number of y ≠ x in N* with |x−y| ≤ n*/2; D_R: each length ℓ ≤ n*/2 with probability τ·2(n*−ℓ)/n*. *These are the probabilities of SW Theorem 2 for the interval N*.* Both sets have the same mean, as Σg(x) = Σ2(n*−ℓ).
* **loose:** Y₁: each number whose stage is j or later and which is not in Y_R, with probability τ₁; D₁: each length ℓ ≤ 0.9n* not in D_R, with the probability (about τ₁ times a constant ≤ 2) that gives D₁ the same mean as Y₁. *No long length is loose.*

These elements are not dedicated to any stage and take no part in the counts of the earlier stages. Earlier stages may have used some of them in advance or as short lengths, in all at most Cn^(1−4a₀).

*In the tree.* **The last node q.** If all nodes that are not leaves have odd degree, there is none. Otherwise q is a node of even degree (so not a leaf), fixed **at the beginning of the whole construction**; q and its neighbours are kept out of all earlier stages (CORNER §6) and come in the last stage.

*Waiting leaves:* n_W leaves chosen at random so that they are the share λ of the edges of this stage; the neighbour must not be an end node, nor q. Let m be the number of inner nodes in pieces (§4), M the number of edges inside pieces, r′ = n_W/m. *After* the inner nodes are placed, each waiting leaf throws its coins; let its parent be on x:
* if x ∈ N*, it goes into **A_R** with probability p_R(x) = τg(x)/(n*·r′c(x)); put p_R(x) = 0 for x ∉ N*;
* if it did not go into A_R, wherever x is, it goes into **A₁** (loose) with probability θ;
* otherwise it is a **main** leaf.

As r′c(x) leaves are expected on x, the expected number of main leaves on x is

> v(x) = (1−θ)(r′c(x)−τg(x)/n*)  (g = 0 outside N*).  (1)

**The counts, and θ.** All this is settled after the end nodes have their numbers (§4) and before anything else is placed. Let F and G be the numbers of free numbers and free lengths at that time, k₁ ≤ Cn^(1−4a₀) the number of kept leaves of stage j−1 that still wait, k = deg q. Each node without a number is an inner node of a piece, a waiting leaf, one of the k₁, or q. The lengths not used are as many as the edges that have none (N lengths, N edges). So

> F = m+n_W+k₁+[q exists], G = M+n_W+k₁+(edges between pieces and end nodes)+(k if q exists).  (2)

Let X, Z be the free numbers and lengths outside the reserve and the loose sets. By (2)

> |X|−m = n_W−|Y_R|−|Y₁|+O(n^(1−4a₀)), |Z|−M = n_W−|D_R|−|D₁|+O(n^(1−4a₀)).

|Y_R| and |D_R| have equal means, |Y₁| and |D₁| too; so the two left sides differ by at most n^(1−3a₀). Move that many elements of the larger side, numbers or lengths ≤ 0.9n*, evenly spread, from X to Y₁ or from Z to D₁. Then |X| = m+n_L and |Z| = M+n_L **exactly, with one number n_L.** *Now choose θ so that Σ_x v(x) = n_L,* that is

> (1−θ)(n_W−Σ_xτg(x)/n*) = n_L.

As Σ_xτg(x)/n* is the mean of |Y_R|, this gives θ(n_W−O(τn)) = |Y₁|+O(n^(1−3a₀)): so θ lies between τ₁/C and Cτ₁, and is a probability. *The loose leaves are as many as the loose numbers, up to n^(1−3a₀), by the choice of θ.* *Checked* with coins as written ([`middle_count.py`](middle_count.py), [output](middle_count.out)): for n = 10⁶ and 4·10⁶ between 82 and 364 elements must be moved, about √n; three loose sets of equal size to 4 %.

(1) is the parent sum of Lemma 8: with p₀(x) = (1−θ)τg(x)/n* it reads v = ((n_L+Σp₀)/m)c−p₀, and p₀ is given beforehand (it does not contain c, also outside N*, where it is 0; the loose leaves are in the factor 1−θ) and at most 2τ. So **Lemma 8 applies to X, Z, m, M, n_L, p₀** and gives c, i, J_I, J_L with Σ_yJ_L(x→y) = v(x).

## 4. Placing the inner nodes

*End nodes,* as in STAGE 4.1 (now L = n^(1/2−γ), the parcel is the whole rest of the tree): at most n^(1/2+2γ), with all nodes next to a placed node and the neighbours of q among them, but not q. Each gets a number y ∈ [N/4, 3N/4], free and outside reserve and loose sets, such that its lengths to neighbours already placed are free, outside D_R and D₁, and different. They are at most 3N/4, so below N−s. Each step has at least νn choices, and all steps before spoil o(n). Then §3 fixes X, Z, θ and Lemma 8 the law.

*The pieces* as in STAGE 4.2 with this law, and these differences:
* Edges to end nodes use lengths *that are due*, in Z: factor ι(|y−g|) as in AA. The normalisers with (g), (g, g′) are side tests; at the start they are between ν and C, because for g ∈ [N/4, 3N/4] a positive share of the partners y of any x has |y−g| ∈ Z. By "near nodes are few" nothing more is needed. These edges, at most n^(1/2+2γ), are not counted in M. They take lengths of Z beyond M, so as many main leaves more are left over in step 5.1; that is far below n^(1−c₄).
* The walk is on all numbers, not from end to end. STAGE Lemma 4 holds with the same proof: two steps lead from x to every free x′ with |x−x′| ≤ ωs, also across N/2, so a constant number of double steps reaches everything. (Its constants depend on ε, like all others.)
* Core tests are Σcι/m, the row sums and the lengths. For the main part, with V(x) = waiting leaves on x (expected part included, as in AA 4.3), the tests (S1) are

> slot on x: Σ_yJ_L(x→y)/v(x)·ι(y)ι(ℓ); number y: Σ_xJ_L(x→y)/((1−c(y))r′c(x))·V(x)ι(ℓ); length ℓ: ΣJ_L(x→y)/((1−i(ℓ))r′c(x))·V(x)ι(y),

 ℓ = |x−y|. They are 1 at the start, as V = r′c there. Side tests: those of STAGE, and (R), (R0), (K) of §5, with V in the same way; at most 90 factors.

*Result.* All pieces are placed; the (S1) tests are 1±n^(−c₃), all side tests within n^(−c₃) of their value at the start. **Then the waiting leaves throw their coins.** A leaf on x is main with probability (1−θ)(1−p_R(x)) = v(x)/(r′c(x)). So with V_m(x) = main leaves on x, the sums Σ_xJ_L/((1−c(y))v(x))·V_m(x)ι(ℓ) have the values of the tests above as means; the same for lengths, and for (R), (R0), (K). By McDiarmid all are right up to n^(−1/4). (v ≥ μ/2, at most Δ leaves at a number.)

## 5. Matching, left-overs, finish

**1. The main part.** The triples (main slot on x, y ∈ X, ℓ = |x−y| ∈ Z) with J_L > 0, all free, get the weight J_L(x→y)/(v(x)(1−c(y))(1−i(ℓ))), between μ/n and C/n. At the end ι(y) = 1/(1−c(y)), ι(ℓ) = 1/(1−i(ℓ)) up to a power of n; so by §4 all sums of weights are 1±Cn^(−c₃). Theorem EGJ as in STAGE 4.3: all is matched up to at most n^(1−c₄) slots, numbers and lengths of X, Z.

**2. The last node q** comes next, **while the reserve is untouched.** Its neighbours are on g₁, …, g_k ∈ [N/4, 3N/4], k = deg q ≤ Δ. Give it a number y ∈ Y_R ∩ [3N/8, 5N/8] of a parity chosen below, with all |y−g_i| ∈ D_R. The lengths are at most 3N/8 < n*/2, and different unless 2y = g_i+g_i′. *Choices:* by the coins of the beginning at least ντ^(Δ+1)n ≥ n^(1−a₀) for each parity and all possible g_i; earlier stages have used at most Cn^(1−4a₀) elements. So there is one.

*The parity.* When everything is placed except the leaves that SW will match, let A be their slots, Y and D the free numbers and lengths. The numbers 0, …, N and the lengths 1, …, N have the same sum, so as in AA 4.8

> ΣA+ΣY+ΣD ≡ Σ(1+deg v)·(number of v) over all nodes v placed by then  (mod 2).  (3)

After q only leaves are placed, and a leaf has weight 2. **So the parity of (3) is known now.** It is even if all other degrees are odd or 1; if there is a q, its own weight 1+k is odd, and we choose the parity of y so that (3) is even.

**3. Long lengths left over,** ℓ > 0.9n*, at most n^(1−c₄): take a loose leaf with parent on x and a loose number y ∈ Y₁ with |x−y| = ℓ. *Test (K):* for each such ℓ there are at least ντ₁²n = νn^(1−60c) such pairs. (At the start a count of pairs of free numbers at distance ℓ with a loose y; by Lemma 6 each place has a positive share of core pairs. A leaf becomes loose with probability θ(1−p_R) ≥ τ₁/C.) As 60c < c₄/2, there is always a choice.

**4. Everything else that is left:** slots, numbers and lengths ≤ 0.9n* left over in step 1; all loose leaves, numbers and lengths not used in step 3; the k₁ kept leaves of stage j−1. Together at most Cn^(1−30c). Cover each by two elements of the reserve:
* a slot on x: y ∈ Y_R with |x−y| ∈ D_R;
* a number y: a leaf of A_R on x with |x−y| ∈ D_R;
* a length ℓ ≤ 0.9n*: a leaf of A_R on x with x+ℓ or x−ℓ in Y_R.

*Test (R0):* at least ντ²n choices each. (A number outside N* is within q₀ of it, so each x ∈ [0, N] has at least n*/4 numbers of N* within n*/2.) The steps before spoil at most Cn^(1−30c), which is less.

**5. The rest.** Every node without a number is now a leaf of A_R whose parent is placed, and every edge without a length is the edge of such a leaf. There are N+1 numbers and nodes, N lengths and edges. So **|A| = |Y| = |D|**, with Y ⊂ Y_R, D ⊂ D_R; and ΣA+ΣY+ΣD is even by step 2. Moving N* to [0, n*−1] changes ΣA+ΣY by 2q₀|A|: still even.

**6. SW Theorem 1** applies to A, Y, D on N*, with P_F, H all triples present, and the weights of SW Theorem 2, w = n*²/(τ²g(a)g(y)G(ℓ)), G(ℓ) = 2(n*−ℓ). They depend on values only, and 1/(P_Fn*) ≤ w ≤ P_F/n*. At most Δ ≤ P_F leaves are at one number. The conditions are the tests (R):

* *(S1).* For a slot a: a sum over Y_R and D_R, equal to 1±n^(−1/3) by the coins of the beginning (SW §6). For a number y: Σ_x(leaves of A_R on x)·w·1[|x−y| ∈ D_R]. Its value at the start is Σ_xr′c(x)p_R(x)·w·1[…] = Σ_x(τg(x)/n*)·w·1[…], *the same sum as in SW §6*, so 1±n^(−1/3). For a length in the same way. The placing changes it by n^(−c₃), elements used by earlier stages by n^(−4a₀)·C/τ², q by O(P_F/n), and steps 3, 4 by at most n^(−30c)·C/τ² ≤ n^(−29c). All this is below P_F^(−10) = n^(−10c).
* *(S2), (S3), (S4).* SW §6 gives for each count a constant share of parameters for which all candidates are *in range*. A slot value x is present here if at least one leaf on x is in A_R: with probability at least V(x)p_R(x)/Δ, in place of τg(x)/n*. So at the start each count is at least (τ/(3Δ))^82·(constant)·n, or n²: at least 2n/P_F, 2n²/P_F. It is a side test. Steps 2–4 cost at most n^(1−29c), n^(2−29c).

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

1. **Lemma 6, the junction:** passed by M1; new since then is only the text on the block core.
2. **The counts in §3:** (2), and θ as the one free quantity that makes them exact.
3. **Step 5.6, (S1):** the leaves of A_R are thinned after the placing, so that the sums are those of SW Theorem 2. (The *sets* are not independent here; only the tests are used, and SW Theorem 1 asks for nothing else.)
4. **The order of the steps in §5:** q before any use of the reserve; its parity is known then.
5. **The black box:** SW Theorem 1 with a c smaller than 10^(−6) (AA §5 says why this is allowed).
6. Lemma S is used O(log n) times with one set of coins (STAGE 4.5).

*Answered (M2):* every node and every edge is placed by exactly one step, table in the report.

*STAGE and CORNER now say* that the reserve, the loose numbers and q with its neighbours are kept back from the beginning.

**Method and credit.** Nothing here is a new method: the law and its correction as in STAGE, random placing after Adamaszek, Allen, Grosu, Hladký, matching by Ehard, Glock, Joos, the exact finish of SW with Montgomery's graph. *Nearest results known to us:* AA (almost every tree), and Adamaszek, Allen, Grosu, Hladký (nearly graceful labellings for bounded degree, with a few numbers more than nodes).
