# Choosing whole pieces without a tower: Long's pair theorem, and our Lemma P′ (1 Jan 2027 UTC)

## 1. Answer

**Long's pair theorem holds: I followed every step and found no gap. Our own version, Lemma P′ (§3), lets a whole piece have as many as a small fixed power of H nodes, and asks for no exponentially small pair loads. But put in place of Lemma Q with nothing else changed, it does *not* lower the height: 16 stays 16. The ladder of degree limits costs just as many exponentials on its own. Only with the ladder gone too does the count fall, from 16 to 10, and that needs one more new argument (§7).**

| question | answer |
|---|---|
| Is the theorem right? | **No gap found** in Part P's theorem, in Part A's sharper form, or in Part O's basis lemma as a count. The exponents of H with which Parts P and A use it come out as he states (program). *Not checked:* that his own laws have the properties he feeds in (V6 §7.4 was read, not attacked), and the rest of his proof |
| What replaces Lemma Q? | **Lemma P′**: pair loads below s⁷/(40K²), s = e/(20(C₀+2)), where Lemma Q has (e·s^(2K+2)λ^(K+2)…)²; and H ≥ X⁴⁰, X a product of the given numbers. Polynomially many scores, as in Lemma Q |
| What is the price? | One more hypothesis: u *independent* requests (numbers, lengths) meet in rows of total weight at most H(D/H)^u. Our laws have it, by the first line of the proof of [Lemma P](reserve_B.md#6-lemma-p) (§6) |
| Can the price be avoided? | No. With small pair loads alone, rows of more than about 2·ln(1/pair load) objects cannot be chosen at all, whatever the method (§5). So "K ≤ log H from pair loads" is what Lemma Q has already, up to the factor ln(1/s) |
| The height of n₀ | Lemma P′ only: **16** exponentials over a power of 1/η, tower of 19 tens, as now. Ladder also replaced by fixed powers of n: **10**, tower of 13 tens, *if* β can be taken of the size of θ (not proved) |

**Status.** §§3 to 6: a complete written argument with no second reader, so no status word yet. §7 is a count, by hand and by program. No step is machine-only. All readers are AI.

**Credit.** The method is C. D. Long's, *An explicit order bound for graceful trees*, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), Part P ("Simultaneous matching by an estimate on pairs of rows") with Part L §1.1 (the continuous process), Part O §1 (counting a basis) and Part A §5: drop an overloaded pair and pay its expected square in advance. It was read only; nothing of it was run or copied. He follows an appendix of A. Younso ([2612.01789](https://hexagonmath.org/2612.01789v4)) for the rounds and cites D. Freedman for the martingale bounds and Ehard, Glock and Joos ([2020](https://doi.org/10.1017/S0963548320000280)) for matchings in hypergraphs. Ours: one size bound K for all rows, which removes the damping of large rows and the high moments of sizes; polynomially many scores in place of lists of prefixes; overloaded single objects dropped in place of a stop, so that no logarithm of H enters the pair loads; the limit of §5; the fit to our laws (§6) and the count (§7).

*Words* are those of [Lemma Q](contacts_B.md#2-lemma-q): object, row, weight, load, test, choice. Two objects are **related** (x ~ y) if they are equal or their tests look at a common choice.

## 2. The attack on Long's theorem

His letters: r_i the size of piece i, M_j = Σr_i^j, 1/K the accuracy, t\* = ln K, B = K/P with P the least chance, s the level at which an unmarked pair is dropped, d for marked pairs.

| point | what I checked | verdict |
|---|---|---|
| **drift of pairs** | w_e·w_f moves by U(e)−1+U(f)−1 and is lost at the rate of rings meeting e or f. So the drift is −2 plus the rate of rings meeting *both*; these contain an object of e∩f, or x ∈ e and y ∈ f, x ≠ y. Also for e = f. The bounds on pair loads are in force up to the drop that is being charged | holds; exact in 300 random states |
| **"J is paid in advance"** | the counting of pairs (e, f) by a basis of the exposed objects: at most 2u−1 factors B at rank u (a marked pair costs (K/P_m)² ≤ B, by KP ≤ P_m²); further basis elements give exp(λr_ir_j); the damping exp(−νr²/2) on both rows pays for exp(νr_ir_j) | holds |
| **the loss J/s** | a drop costs Σr_e·w_e ≤ Σr_e·w_e·(Σ√r_f·w_f)/s. Summed over pairs it is charged to (e, f, x, y) with xy unmarked in both, all counted in J. Drops at time 0 included; the other drops only lower the product | holds |
| **Hölder for the jumps** | v_x ≤ s^(2/3)u_x^(1/3) with Σu_x ≤ 1; then twice more, with ring rows f weighted by \|f\|⁴: V = s^(4/3)(N+M₄)^(1/3) | holds |
| **second moments** | a term vanishes unless some object of f, unmarked with the pin, is related to e off the pin. The powers 1/p at the pins fit Z(e, f) exactly. 4J and 2J are generous | holds; 400 systems in exact fractions: at most 0.18 of the bound |
| **pinned loads** | the load at x, without its own factor, is independent of the test of x, because no row holds two related objects. So the expected loss may be multiplied by p_x. The marked partner is treated apart (moment of order q₀) | holds. *This hypothesis is needed:* without it the loss at a rare object is not p_x times the excess |
| **stops** | downward jumps only, drift at most 0 after the factor e^(−(k−1)t), so the chance of a rise by g is at most exp(−g²/(2v)) | holds |
| **all prefixes** | G+(1−e^(t−t\*))C plus what was dropped, each at its own factor, is a martingale; its squared jumps over one partition are at most r_f²+(Σw_e r_e)²; l levels of a binary tree and Cauchy give l² | holds |
| Part A (5), (6) | one rare object in a row; the "−2" of the drift kept; C_L·R_L^(3u−1) | holds |
| Part O, basis lemma | choose u independent requests, at most (10³c)^u roles, H^(ℓ−u) tuples on ℓ ≤ 2u nodes | holds, given the bound (10⁴/(ωτH))^ℓ for the values of ℓ nodes |
| numbers | all exponents in Part P and Part A, recomputed | agree; the closest is a tail of exponent 0.004 in Part A, real at his size |

His warning that a large piece is not harmless "if it is the only supplier of a pin" is no gap in the theorem: such a piece would break the hypothesis on loads, and the theorem does not claim the case.

## 3. Lemma P′

*Setting, as in Lemma Q.* H is a whole number. There are at most C₁H independent **choices**. **Objects**: at most C₀H *single* ones, and for each i in a finite list at most 2H *pair objects of i*, with λ ≤ λᵢ and Σλᵢ ≤ 1, 0 < λ ≤ 1. Each object x has a **test** with chance p_x > 0 of a yes; each test looks at ≤ b choices and conversely, b ≥ 1. **Rows**: non-empty sets e of at most K objects (K ≥ 2), repetitions allowed, weights w_e ≥ 0 of total at most C₀H, C₀, C₁ ≥ 1; the load of x is at most p_x. At most H^A **scores** with values in [0, 1], and at most H^A **further counts** exactly as in Lemma Q (A ≥ 1 whole).

*New.* In each row some pairs of single objects are **marked**, no object in two of them. In each row some subsets are called **free** (every subset of a free set is free, the empty set too), such that:

* **F1.** One object is free. Two objects of a row that are not marked there are free.
* **F2.** If I₀ ⊆ S ⊆ e and I₀ is free, there is a free I with I₀ ⊆ I ⊆ S and |S| ≤ 3|I|.
* **F3.** For each set I of u ≥ 1 objects, the rows in which I is a free subset have total weight at most **H(D/H)^u** (D ≥ 1).
* **F4.** Let a_xz be the weight of the rows in which xz is marked. For each x and each object y, the sum of a_xz over z ~ y is at most **κ**.

> **Lemma P′.** *Let 0 < e ≤ 1 and*
>
> *s = e/(20(C₀+2)), κ = s⁷/(40K²), X = 10(A+1)(C₀+2)C₁·K·D·b/(sλ).*
>
> *If F1 to F4 hold and **H ≥ X⁴⁰**, then there are an outcome of the choices and a set of rows, no two with a common object and all using only objects whose test says yes, such that every score is within eH of its weighted sum, and every further count is within H^(q−1/3) of its mean.*

*Example of free sets* (the use we have): a piece of the tree. Draw its nodes and one extra point, "the ground". The number of v is a line from v to the ground, the length of an edge uv is the line uv, the length of a contact of v is a second line from v to the ground. Free: no closed loop. Marked: the two parallel lines of one v. For a leg of 2 nodes v, w with a contact at v: 5 requests (two numbers, two lengths, one piece), and the number of v, the length of vw and the piece are free; they fix the rest.

*Against Lemma Q.* K enters by K² and X⁴⁰ only: **K may be as large as a small power of H.** λ and b enter κ only through F4; if each marked pair has load at most κ₀, then F4 holds with κ = 2b²κ₀.

## 4. Proof

Let N ≤ (C₀+2)H/λ be the number of objects, Δ = 2b² (an object is related to at most b²+1 ≤ Δ objects, itself included), T = ln(1/s), and

> β = 1/(s²λ), κ̄ = s⁴/(10K²), d = sκ̄, σ = H^(−1/2), J = 3C₀K²Δβ⁶D².

As s ≤ 1/60, X ≥ 3600. We use J ≤ X¹², e ≥ 1/X, and H ≥ X⁴⁰. "Small" means at most eH/1000; every loss called small is at most H^(0.9) and comes from these three by comparing exponents (each is an inequality in `constants.py`).

### 4.1 Left out at the start

* Rows with a single object of chance below s, or a pair object of i of chance below sλᵢ: weight at most (C₀+2)sH. From now on p_x ≥ s for single objects, p_x ≥ sλ for all.
* Rows with two related objects. Marked: at most C₀Hκ, by F4 with y = x. Not marked: at most N·Δ·D²/H, by F1 and F3: small.

So **the tests within a row are independent.** All later steps only lower loads and weights, or are followed in time.

**Counting meetings.** For rows f and a set E of objects let S_f be the set of objects of f related to one in E.

> **(M1)** *If |E| ≤ m and β³mΔD/H ≤ 1, then Σ w_f·β^|S_f| over the rows with S_f ≠ ∅ is at most 2β³mΔD.*
>
> **(M2)** *Σ w_e·w_f·β^|S_f|, over all rows e, f (E = e) and all ordered pairs (x, z) with x ∈ e∩f, z ∈ S_f, z ≠ x, xz not marked in f, is at most J.*

*Proof.* (M1) By F2 with I₀ = ∅, S_f contains a free I with |S_f| ≤ 3|I|, u = |I| ≥ 1. There are at most (mΔ)^u/u! sets I of objects related to E. By F3 the sum is at most H·Σ_u(β³mΔD/H)^u/u!. (M2) Fix e. There are K choices of x and KΔ of z. {x, z} is free in f (F1); extend it to I with |I| = 2+v and |S_f| ≤ 3(2+v). The sum over f is at most β⁶(D²/H)·Σ_v(β³KΔD/H)^v/v! ≤ 3β⁶D²/H. Sum over x, z and over e, of weight at most C₀H. ∎

### 4.2 The tests

Write Z_x = (test of x)/p_x, of mean 1, and v_e = w_e·ΠZ_x over x ∈ e. The mean of v_e is w_e.

**Two rows.** For rows e, f the mean of ΠZ over e times ΠZ over f is at most Π1/p_y over y ∈ S_f (E = e): bound these factors by their largest value; the rest of f is independent of e and of itself, mean 1. The same for more rows, each against all earlier ones, and if some of the products are replaced by 1.

**Scores.** Let q = 8(A+1) and let a be a score. In the q-th moment of Σa_e(v_e−w_e) a term with rows e₁, …, e_q is 0 if one of them has no object related to an object of another (that factor is independent of the rest, with mean 0). Otherwise join rows that meet; no row is alone, so in some order at least q/2 rows meet an earlier one (each component from a root: m−1 ≥ m/2). Expand each factor into two terms; choose the order and the q/2 steps: q!·4^q ways. Sum from the last row back: a step that has to meet costs at most 2β³qKΔD by (M1), any other at most 2C₀H. So the moment is at most q^q·4^q·(4C₀H·β³qKΔD)^(q/2), and

> chance of a deviation above H^0.9 ≤ (64q³C₀KΔDβ³·H^(−0.8))^(q/2) ≤ (X⁶H^(−0.8))^(4(A+1)) ≤ H^(−2.6(A+1)).

**Further counts.** One choice moves a count by at most 2C₁H^(q′−1), q′ its exponent, and there are C₁H choices: a deviation above H^(q′−1/3) has chance at most 2exp(−H^(1/3)/(8C₁³)) (bounded differences).

**Marked pairs.** If x, y are marked in some rows, let Y be the sum of v_e/(Z_xZ_y)/(p_xp_y) over these rows; it is independent of the tests of x and y, and the load of these rows is at most Y·(both say yes). Its mean is at most a_xy/(p_xp_y) ≤ κ/s² = d/4. In its variance a pair e, f counts only if some z ∈ f off x, y is related to e off x, y. As marks are disjoint, xz is not marked in f. Take x as the first of the two in a fixed order; then y is known from f and x. So Σp_xp_y·Var Y over all pairs is at most J, by (M2). *Delete these rows if Y > d/2.* Then Y ≤ 2(Y−mean) ≤ 8(Y−mean)²/d. Mean loss in all: at most **8J/d**, small.

**Single loads.** The load at x is at most (test of x)·Y_x, Y_x = Σ_(e∋x)(w_e/p_x)·ΠZ over e without x. Split Y_x = D_x+U_x: D_x has of this product only the factor Z_y of the marked partner y of x in e (1 if there is none).

* *D_x* has mean at most 1, and is constant if x is a pair object. Variance: only related partners y ~ z count, so at most Σ_y(a_xy/p_x)·Σ_(z~y)a_xz/(p_xp_z) ≤ κ/s².
* *U_x* has mean 0. In the mean of U_x² a pair e, f counts only if some z ∈ f, not x and not its partner, is related to e off x. So Σp_x·(mean of U_x²) ≤ 4J by (M2).

Scale down rows until every load is at most 1. The loss is at most Σ(test of x)·max(0, Y_x−1), of mean at most Σp_x(Var D_x)^(1/2)+Σp_x(mean U_x²)^(1/2) ≤ **C₀Hκ^(1/2)/s+(4NJ)^(1/2)**. The first is at most 0.2s²·C₀H, the second small.

Last, multiply all weights by 1−s. Now *single loads are at most 1−s, and the load of the rows marking a given pair is at most d/2.*

### 4.3 The process

Fix the outcome of the choices; only objects with a yes count. Time runs from 0 to T. Call a row *live* if it has not been removed, w_e(t) its weight. To each live object add a dummy row {x} that fills its load up to 1. Each live row, dummies too, *rings* at rate w_e(t). When f rings, all its objects die and every row meeting f is removed; if f is real it goes into the selection M. Between rings w_e grows at the rate (U(e)−1)w_e, U(e) the total rate of rows meeting e.

*Basic fact.* A live row is lost at rate U(e), so the mean of w_e falls at the rate w_e, exactly the rate at which e is selected.

*Three rules.*

1. If the rows in which xy is **not** marked reach load σ at {x, y}: **delete these rows.** (At time 0 too, one pair after another.)
2. If the load of a single object reaches 1: delete its rows.
3. If the rows marking xy reach load d·e^t ≤ κ̄: stop; the run has failed.

Loads rise only continuously, so they are at the limit when a rule acts. A pair, or an object, is treated only once. There are finitely many events and bounded rates. Up to a stop each pair of objects has load at most κ̄+σ from real rows.

**Rule 1: what it costs.** Take two rows e, f, perhaps equal. While both live, w_e·w_f grows at the rate U(e)+U(f)−2 and is lost at the rate of rows meeting e or f. So its drift, relative to its size, is

> −2+(rate of the rows that meet both e and f) ≤ |e∩f|+K²(κ̄+σ):

a row meeting both contains an object of e∩f, each of load 1, or some x ∈ e and y ∈ f, x ≠ y. Deletions only lower the product. So up to any stopping time its mean is at most its start times e^(T|e∩f|)·e^(TK²(κ̄+σ)), and the last factor is at most 3, as TK²κ̄ ≤ s³/10. When rule 1 acts at xy, the load ℓ ≥ σ is deleted, and ℓ ≤ ℓ²/σ; here ℓ² is the sum of w_e·w_f over rows e, f that both contain x, y unmarked. The mean at the start, over the tests, is at most w_e·w_f·Π1/p_y over S_f. Since e∩f ⊆ S_f and e^T = 1/s, both factors together are at most β^|S_f|. So by (M2) the mean of all weight ever deleted by rule 1 is at most **3J/σ = 3J·H^(1/2)**, small. *(This is the point where Lemma Q pays s^(−2K): there a pair load must survive the largest possible growth; here only its expected square counts, and two rows with many common objects are rare by F3.)*

**Jumps of a load.** Let x be a live object and f a ringing row without x. The load of x falls by at most Σ_(z∈f)(v_z+m_z): v_z from the rows through x and z where xz is not marked, m_z from the others. Here v_z ≤ σ, Σ_z v_z ≤ K, m_z ≤ κ̄, Σ_z m_z ≤ 1. With all loads 1,

* Σ_f w_f(Σ_(z∈f)v_z)² ≤ K·Σ_z v_z² ≤ K²σ;
* Σ_f w_f(Σ_(z∈f)m_z)² ≤ 2κ̄+σ: the squares, and the pairs marked in f (by 2mm′ ≤ m²+m′², marks being disjoint), give κ̄ each; other pairs z, z′ meet with load at most σ, and Σm_zm_z′ ≤ 1.

So the squared jumps have rate at most 2(K²σ+2κ̄+σ); without κ̄ if x is a pair object.

**Rule 2: what it costs.** Follow the load of x, frozen when x dies. Its drift is Σ_(e∋x)w_e(U(e)−1−(U(e)−U(x))) = Σw_e(U(x)−1) = 0, as U(x) = 1; deletions lower it. To reach 1 it must rise by s. By Doob's inequality the chance is at most T·2(K²σ+2κ̄+σ)/s². Each time at most weight 1 is lost. Mean loss at most

> C₀H·4Tκ̄/s²+N·2T(K²+1)σ/s² ≤ 0.4s·C₀H/K²+(small).

**Rule 3 is rare.** The load of the rows marking xy, times e^(−t) and frozen when x or y dies, has drift at most 0 (the two objects are met at rate at most 2). It starts at most at d/2 and must reach d. In the rows concerned xz is not marked for any third z, so its squared jumps have rate at most K²σ. All jumps go down, so the chance is at most exp(−d²/(8TK²σ)) (for a process with drift ≤ 0 and downward jumps, e^(−y) ≤ 1−y+y²/2 makes exp(θ·rise−θ²·(sum of squared rates)/2) a supermartingale). Over at most N² pairs: N²exp(−H^(1/2)/X¹³) < 0.01.

**Scores.** For a score a let G be its value on M, C = Σa_ew_e(t) over live rows, and L what was deleted. By the basic fact G+C+L has drift 0. A ring changes it by at most K, and the rings have total rate at most N. So a deviation above h = H^0.9 has chance at most 2exp(−h²/(4(K²NT+Kh))) < 0.01·H^(−A).

**What is left at T.** The mean of the total weight left is at most e^(−T)·C₀H = **sC₀H**.

### 4.4 One outcome

All bad events together have chance below 1/4. The mean of the sum of all losses is at most half the entries in the last column; with chance at least 1/2 the sum is at most twice its mean. So some outcome of the choices and the process has neither. Take its M: disjoint rows, all tests yes.

| loss, in units of eH (e = 20(C₀+2)s) | at most |
|---|---|
| rare objects, (C₀+2)s | 0.05 |
| factor 1−s | 0.051 |
| related marked objects; trimming, D_x (doubled) | 0.001 |
| rule 2, marked part (doubled) | 0.01 |
| left at T (doubled) | 0.1 |
| all "small" ones: related objects, marked pairs, U_x, rule 1, rule 2's rest, two deviations | 0.01 |

Together below 0.3. A score of a lost row is at most its weight. ∎

## 5. Pair loads alone are not enough

> *Let R ≥ 10 and K ≥ 2·ln R+2. For H large there are objects 1..H and rows of K objects each with equal weights, loads at most 1, total weight (1−o(1))H/K and pair loads at most 3/R, such that no set of disjoint rows covers 0.9H objects.*

*Proof.* Take HR/K random K-sets with weight 1/((1+o(1))R). (R up to H^(1/4), K up to H^(1/8): the mean number of pairs in 4 of the sets is at most H²(RK/H)⁴ → 0; loads are near their mean.) The mean number of ways to choose k = 0.9H/K of them that are disjoint is at most (eR/0.9)^k times the chance that k random K-sets are disjoint, which is exp(−H(0.9−0.1·ln 10)+o(H)). Per object the logarithm is 0.9(1+ln(R/0.9))/K−0.67, below 0 when K ≥ 2 ln R+2. ∎

So with an error below 1/10 of the number of rows, Lemma Q's K ≤ ln(1/κ)/(4 ln(1/s)) is right up to the factor ln(1/s), and **something like F3 is necessary** for longer rows: a row of K objects must be *very* light, not just its pairs.

## 6. The fit to our middle case

> **(S)** *Under L1 to L4 of [Lemma P](reserve_B.md#6-lemma-p), with B = 5/(ωτ): the rows of the pieces, with the free sets of the example in §3, have F1 to F3 with D = 100K₀B² (the reserve's rows included).*

*Proof.* The first line of the proof of Lemma P: *ℓ given nodes of reference have given final numbers with chance at most (2B/H)^ℓ.*

* **F1.** Two lines close a loop only if they are parallel. By L4 these are the number and the contact length of one node, the marked pair. The piece itself is added to every free set.
* **F2.** Free sets are the loop-free ones, so a free I₀ extends to a largest one in S. In a connected part with v nodes and the ground: v lines are free, and there are at most 2v+(v−1) in all. Without the ground there is no loop, as T is a tree and shrinking an open window keeps it one. The piece adds 1 to both counts.
* **F3.** Choose which entries of the piece the u objects are: at most (3K₀)^u ways. They touch ℓ ≤ 2u nodes. Lengths have two signs, and each part without the ground has one number to choose, so at most 2^u·H^(ℓ−u) lists of numbers fit. Chance at most (3K₀)^u·2^u·(2B)^ℓ/H^u ≤ (24K₀B²/H)^u. Over 2H pieces: at most H(48K₀B²/H)^u. If one of the objects is the piece: (24K₀B²/H)^(u−1) ≤ H(D/H)^u.
* *The reserve's rows* (at most 6 entries, lines on 4 points, every two free, |S| ≤ 2·rank): one free entry at most load 1, two 500/M, three fix the row, at most 6⁴ rows of weight at most 1/M². So at most H(1300/H)^u. Add the two. ∎

**F4, in place of §5.2 of [contacts_B](contacts_B.md).** At a site that is not listed, with share x, the number and the contact length of a node are a marked pair of single objects, of load at most C₂x. So F4 holds if 2b²C₂x ≤ s⁷/(40K²). With b = 1000b₀Λ′/(λ²ν):

> x ≤ **κ(λ) = c₁λ⁴, c₁ = s⁷ν²/(8·10⁷·K²b₀²Λ′²C₂)**, in place of c₁λ^(K+6) with c₁ exponentially small in K.

Everything else in Lemma C and in the selection reads as before. Row 5 (pair loads) and row 7 (deviations) of the recipe become H ≥ X⁴⁰. *Checked by me as a reading of our own pages, not rewritten.*

## 7. What becomes of the height

"Height k" as in [the recipe](middle_case_B.md#9-the-recipe-for-nη): exp applied k times to a fixed power of 1/η. In one run, write h for the height of K₀.

**Lemma P′ alone: nothing is gained.**

| | 1/c₁ | exponent of the ladder after I = ⌈40K₀/ω⌉ rungs | 1/λ_I |
|---|---|---|---|
| Lemma Q | h+1 | (K+6)^I: height h+1 | h+2 |
| Lemma P′ | **h** | 4^I: height **h+1** | **h+2** |

log(1/λ_I) is about (power)^I·log(1/c₁). With Lemma Q *both* factors have height h+1; Lemma P′ lowers one, and the other stays, because the number I of rungs is itself of height h. So the last column, and with it β and the next run, do not move. The [map](../long_bound_map.md) expected one exponential less in each run from this step alone; that is wrong. The two savings come only together.

**Ladder gone as well.** Let "listed" mean: more than n^(1−p) contacts, p a small fixed number. X contains b/λ, so λ^(−3); 120p < 1 is enough, and with p = 1/240 the row reads H ≥ X₀⁸⁰, X₀ of height h. No λ_I is left. Two things would have to be proved; neither is done here:

1. *No gap between listed and not listed.* F4 is a sum over the partners in **one block**, so this looks reachable: give sites of middle share local numbers at least a block apart, so that each block sees at most one of them (Long's "medium" sites).
2. *β no longer comes from λ_I.* Now β = ηλ_I/2000 keeps windows away from listed sites. With n^p listed sites this fails: all windows could hang at listed sites, none of which has βn of them, and β must not shrink with n. Windows at listed sites would have to be allowed (the obstacle is at the end of [contacts_B §5.4](contacts_B.md#54-many-hubs)). I assume this can be done with β of the size of θ.

| tens for each list, η = 1/(2·10⁵⁶¹⁰) | even, many hubs | even, one hub | saved, many | saved, one | n₀ below a tower of |
|---|---|---|---|---|---|
| Lemma Q and ladder (now) | 6 | 10 | 13 | 17 | 19 |
| Lemma P′ and ladder | 6 | 10 | 13 | 17 | **19** |
| Lemma P′, powers of n, β as assumed | 4 | 6 | 9 | 11 | **13** |

(One ten in each comes from 1/η = 2·10⁵⁶¹⁰ itself, so the heights over 1/η are 16, 16, 10.) The 10 that remain: g, D₂ = g^(K_path) and s′ = g^(−2ℓ) in the opening make 3 in the first run and 2 in each of the other three, and c(d) = p₁^(d+1) at the saved node 1. So **the opening is then the whole tower**, not the matching.

## 8. Programs

[Folder](../../tools/meet/referee/check_pair_theorem/), `run.sh`, about 2 minutes. They test; no step rests on them. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `constants.py` | all inequalities of §4 at 20000 choices of K, e, C₀, C₁, λ, b, A, D (K up to 10³⁰), H = X⁴⁰ and above; Long's exponents in Parts P and A | all hold; total loss at most 0.20e; his exponents agree |
| `exact.py` | 400 small systems with shared tests, all outcomes, in fractions: the bounds 4J and J; 300 live states: both drifts, the squared jumps; 300 random pieces: F2 and the count in F3; the sign in §5 | all hold; at most 0.18 of 4J and J, 0.05 of the jump bound, 2.80 of 3 in F2 |
| `process.py` | the process on 1500 objects, rows of 3 and 4, steps of 1/100 | selected 0.80 and 0.69 of the weight, where 1−s is 0.80 and 0.70; deleted 0.03 and 0.01 |
| `heights.py` | the recipe with the three rules of §7, every operation rounded up | the table in §7 |

*Correction (1 Jan, from the writer):* the two runs of `process.py` shown are not the first settings tried. Earlier settings deleted 17 to 33 per cent of the weight. So the program supports the bookkeeping only, not that deletions are rare; that rests on the argument.

*Not tested:* H near X⁴⁰ (out of reach), the process with marked pairs, whole trees.

## 9. Words

| handle | plain meaning | example |
|---|---|---|
| marked pair | two requests of one row that come from one node, so they often come together | number 12 and length 10 of a node next to the site on 2 |
| free set | requests of a row none of which follows from the others | the numbers of v and w; but not together with the length of vw |
| ring | the moment a row is offered for selection; it takes its objects with it | |
| dummy row | a filler for one object, so that every object is asked for at total rate 1 | |

**For a reader who attacks this page:** press (M2) together with rule 1 (that e^(T|e∩f|) and Π1/p together stay below β^|S_f|), the independence used for Y and Y_x in §4.2, and F2 to F3 for open windows in §6.
