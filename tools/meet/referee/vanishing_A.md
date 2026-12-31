# Referee A: VANISHING Theorem V (a vanishing share of leaves), 31 Dec 2026

[Brief](../../../notes/briefs/2026-12-31_vanishing_referee.md). Read in full: [the leafy proof](../../../notes/proofs/leafy_B_31dec.md) = (B), then [VANISHING](../../../src/blurred/VANISHING.md) (at b2f7e54), [PATHLIKE](../../../src/blurred/PATHLIKE.md) §1 with the [report](pathlike_A.md) on it. I wrote none of these. Own programs in [`work_vanishing/`](work_vanishing/) (`corner.py` was read, no code shared). The referee is an AI model.

## Verdict

**The plan stands, and I found nothing that kills Theorem V. As written, §3 breaks in one place: Lemma 3 does not follow, because the random zone R₀ is not clean (item 1). I give a mend; it changes the corner rule.** Four more places are wrong or missing as written, and have short mends (items 2–5). With items 1–5 changed I believe the theorem. All mends below are **mine and unrefereed**; items 1 and 2 are new argument and should be read by somebody else.

| brief | part | verdict |
|---|---|---|
| 1 | mend of PATHLIKE 1.4 | **stands with these words** (item 6) |
| 2 | §3: independence, concentration | **breaks here**: R₀ (item 1); 𝓗₁ does see R₀ (item 2). 𝓗₂ against R, coins, labels, far nodes: stand |
| 2 | §3 (d), low and high agree | **false as written** (item 3) |
| 3 | Lemma 1, K, circle in the constants | stands, no circle; two conditions to write down (item 7) |
| 4 | Lemma 2, table, H(z), fronts | stands as a statement about filling; must be changed for items 1–3 |
| 5 | Lemma 2⁺, Lemma 5 with places missing, (c) | stand; (c) needs one more line (item 8) |
| 6 | point 2 with e₀²t; (B) §7 | stands with these words; one number of (B) 7.1 must change (item 4) |
| 7 | rest of the table in §1 | stands |
| 8 | the tree, (B) 4.4 with larger B | stands; "old g" needs a word (item 5) |

## 1. Breaks: far nodes sit inside R₀, and the greedy rule reacts to rotations in R₀

*Where.* Lemma 3, "at y": "in R₀ and R each number is a slot with the same chance K/(g+1), so the mean is 1"; and "one rotation changes a sum by at most K terms".

*Why not.* Row 2 of the table puts far nodes on y ∈ [7z/8, z]. For 0.04T < z < 0.09T such y lie in R₀ = (0.04T, 0.08T]. The table takes R₀ away from the slots x only, not from the far nodes y. Then:
* (a) A number taken by a far node is no slot. So the mean at y is Σ over z of 1[z−y is not taken], suitably normalised, not 1. The share of taken numbers in R₀ is about C/g.
* (b) The junctions of paths in R₀ have places from 0.08T on. The greedy rule fills them with far nodes, some of them again in R₀. Every one shifts all later nodes of the zigzag by one number. So one rotation in R₀ moves *all later slots of R₀*, not K of them, and McDiarmid as quoted does not apply.

*How bad.* An error of order 1/g is not T^(−b): g may be as small as K = C₈ln(1/σ) (a tree with one well-branched part and long bare paths), while T ≥ s₀³ is a large power. The argument then allows about M/g ≈ T/g² unmatched places. They would be filled from the stock by "any free y", without any pattern, and T/g² is far above e₀²T. So neither "all but T^(1−b)" nor point 2 follows.

*By program* (g = 101, 201, 401): far nodes take 1.0–1.5%, 0.5–0.65%, 0.25–0.32% of R₀, so about 1/g; at single y up to 13% of the terms are lost (only 30 terms each there). In the zone R nothing is taken, as the page says.

**Mend.** Make R₀ shorter and forbid it to far nodes. R₀ := (0.04T, 0.05T]; the rows between 8g and T/2 become

| z | far node y | x |
|---|---|---|
| 8g ≤ z ≤ 0.04T | ≥ 7z/8 | ≤ z/8 |
| 0.04T < z ≤ 0.06T | in [0.6z, 0.04T] | in [z−0.04T, 0.4z], length ≥ 0.004T, all below R₀ |
| 0.06T < z < T/2 | ≥ 7z/8 and > 0.05T | ≤ z/8 and < z−0.05T, less R₀ |

Now a far node made at place z′ is passed at place ≥ 1.2z′ (less the front difference), so H(z) ≤ 2z/g+1+H(z/1.2), which is ≤ Cz/g as before; C_\*, K_\* are chosen after this C. R₀ still has about 0.02KT/g slots against M ≤ 3T/g. Then the numbers that the paths of R₀ take are fixed before the first rotation there, each number of R₀ is a slot with chance exactly K/(g+1), and one rotation moves the slots of one path only. *Run:* 45 of 45 corners filled exactly with this rule.

## 2. 𝓗₁ is not independent of R₀ as claimed; what is true is enough

*Claim (§2, §3, §6.1):* 𝓗₁ consists of fixed path starts and of places that depend on the rotations in R only.

*False.* A path start in (0.55T, 0.82T) has the place (nodes before it)−1+(far-node numbers passed before it). How many are passed below 0.55T depends on the rotations in R₀ and on the greedy choices. *By program:* same rotations in R, other rotations in R₀: of the 185 places of 𝓗₁ at most 1 is common; after a shift by −5, −1, −3, … **all** are common. The mod-g pattern of 𝓗₁, which is what matters, moves with R₀.

**Mend.** The shift is the only influence. Let q be the number of far-node numbers passed before the zone, both ends together; it has at most CT/g values. For *fixed* q, 𝓗₁ is a function of q and of the rotations in R (indexed by position). For each q the sum at each y fails with probability ≤ exp(−T^b); add over all q. So the sums are right for the true q too. This needs item 1 (slots of R₀ depend on nothing but their own rotations).

*Margins are needed as well.* The two fronts may differ by up to 0.001T. With far nodes up to 0.55T and R starting at 0.55T, some places just above 1.1T can be jumped because of a far node, and the first paths of R can have junctions below 1.1T, which the greedy rule fills in (0.82T, 0.95T): then 𝓗₂ does see R. A strip of 0.001T holds up to CT/g such places, not T^(1−b). Take far nodes ≤ 0.54T in row 3 (length still ≥ 0.06T) and R = (0.56T, 0.61T].

*What stands:* 𝓗₂ does not see R (fixed number g of numbers per path; program: 𝓗₂ identical when R is thrown anew). It may see R₀, harmless. The rotation gives each slot each of the g positions with chance 1/(g+1) (redone by hand). The coins of 𝒴, 𝒵 come last and are independent of slots, 𝓗 and labels. The mean at z is 1, at a slot ≤ ¾. Theorem EGJ with D = T^(1/2) applies. Far nodes are different and not adjacent.

## 3. Low and high do not agree as (d) says

(d) is needed: Lemma 2⁺, the counts at each end in (B) 7.1, and the fair sides of the parcels all use that both ends lose equally many numbers in each stage. Two things spoil it.

* **The fronts.** In raw coordinates (d) may hold, but stages use u = y−T_l, y−T_h. The rule allows T_l−T_h of order T/g (all far nodes low whenever possible: 616 to 1,700 at T/g = 300 to 500, that is 2.1 to 3.4 times T/g; T = 30,000 to 120,000). Shifting ρ by CT/g changes counts at level T by CT/g², again above e₀²T for small g.
* **"The mirror rule."** Different paths have *different* slot patterns. Consecutive paths start at different ends, but if every path starting low has its slots at odd positions and every path starting high has them at even positions, **all slots are low**. Then the third part of ρ is 0 at one end and doubled at the other: a difference of order 1/g. (With parities at random the program sees an imbalance of up to 9% of the stock.)

**Mend.** (i) In each path give half of the slots at odd positions and half of those at even positions to the greedy rule, the rest to the stock. (ii) Order the paths by the number of slots at odd positions. Then in every beginning low and high slots of each sort differ by at most CK (an alternating sum of a monotone sequence), so the third part differs by ≤ CK·(1/g)/(KT/g) = C/T. (iii) From z ≥ Cg on let the ends of the far nodes alternate; both ends have ≥ cKz/g candidates by (ii). Then T_l−T_h is bounded by an absolute constant. *Run:* |T_l−T_h| ≤ 99 for T = 30,000 to 120,000 (alternation from z = 40g, so up to about 90 free choices before it), stock imbalance ≤ 86 of 37,214.

## 4. (B) 7.1: the number of waiting leaves

(B) chooses ⌈λκs/2⌉ waiting leaves with low and with high parent. With 𝒵, 𝒴 a stage has only (1−ρ̄_j)κs places, and Lemma 2⁺ wants (1−ρ̄_j)λκs/2. The difference is about λκs/g, which may be far above e₀s, so Lemma 6 would not apply. **Take ⌈λ|Z|/2⌉.** Not mentioned in §4 of the page.

*The rest of point 2 stands.* I went through every s^(1−a) in (B) §7:
* choices of end nodes, tests with χ, availability in (Q1), (Q2), point 5: needed is only a small share of νs; e₀² ≤ ν/C does it;
* surplus σ ≤ Ce₀²s: a random choice costs each z a share Ce₀²/ν of its kept leaves, so point 5 survives with ν/2;
* what the steps of one stage spoil: still s^(1−c₄) against s^(1−a), since e₀²t is never made by a stage;
* core tests: exact at the start by (L), so e₀²s is not an error there.

*Words:* write the state as C_a t^(1−a) + (elements of the cloud, ≤ M+T^(1−b)). With e₀²t for all t, as printed, §8 would not follow; §8 of the page does use M ≤ n^(Cc), which is right.

## 5. "Old" placed neighbours

(B) 7.2 says: if g is old, g = −i with i ≤ s^(1/4). Here B also contains far nodes on numbers up to u ≈ s₁+T, on the inner side. Their neighbours come at s ≥ T₁, and one needs s₁+T ≤ T₁^(1/4) or so. T₁ = (Δ|W|)⁴ does not give this for s₁ = Tσ^(−K₁) by itself. Put **T₁ := (Δ|W|+s₁)⁴**, still a power. Then g+y ≥ 1.1s > s_{j+1} as before.

*Checked besides:* X₀ has at most two edges to W for any finite B, disconnected or not; dropped nodes lie in S or outside, are neighbours of B, hence in W; |W| ≤ C|B|; the number of components changes by ≤ |B| ≤ T₁^(1/4); |B|/n → 0 against σ; the two forbidden slots of stage 0; early numbers (𝒴 is empty below 0.015T and 3s₀² < 0.015T); ≥ 40s₀² stock slots of different depth.

## 6. The mend of PATHLIKE 1.4: stands

* *Weights that are fixed:* the kernel of Lemma 3, the densities f(x)χ(x) and d(ℓ) (jumps at q₀, H₀, 0.9n\*, otherwise Lipschitz), 1/d, a_R, and the first correction f₀, solved in integrals. *What sees the coins:* θ, m, M, n_L (numbers only), the constants added to c and i, and the second correction f₁.
* *Exact counts with p₀.* Take ideal values |X|₀ = ∫fχ, |Z|₀ = ∫d, n_{L,0}, and m₀, M₀ from them. The real ones differ by O(n^(1−a/2)). θ₀ is a fixed number, and |θ−θ₀| ≤ power·n^(−a/2), small against τ₁ as 30c < a/2. So p₀ is a fixed function up to n^(−a/2). The two count modes are met in the integrals because ∫fχv = ∫fχ(1−c) = ∫d(1−i). **Write this: m₀, M₀, θ₀ must be fixed before the coins, else f₀ is not a fixed weight.**
* *Size of what is left:* sampling n^(−1/3); up to n^(1−a/2) moved elements, possibly all in one window: n^(−a/2). So power·n^(−a/2) is right, and f₁ has this size.
* *Positivity:* |f₀| ≤ power·τ, and τ beats powers of σ as c_F is fixed before c. v ≥ λ/C since p₀ ≤ 2τ.
* The (g′) tests are then typical sums of products of independent coins (y, |x−y|, |y−g|, |y−g′|; two of these lengths agree for O(1) values y). Later drift: (C/η)^C, as in 1.3.

## 7. Lemma 1, the logarithm, the order of the constants: stands

Order found: Δ → (λ, η, ε, ν, e₀ as powers) → K₁ → C₈ → K → C₁ = Δ^(9K+60)/σ → g ≤ σ^(−C) → K₀, T → s₁ → W, T₁ → c_F → c. No arrow goes back; e₀ and ν see ρ only through 1−ρ ≥ ½. Distances: paths in one part are ≥ 24 steps of R apart. Halving leaves K usable branch nodes. (e): each doubling costs at most M side edges (own computation: 0.46 to 0.95 M), so K₁log₂(1/σ)+6 doublings against |S| ≥ 0.4KT/g: C₈ = CK₁ is enough.

*To write down:* K₀ large **after K₁**: ρ at level s₁ is about σ^(K₁)/g and must be ≥ T^(−1/4), and the left-out weight is s₁T^(−1/4) = T^(3/4)σ^(−K₁).

## 8. Smaller points

* **(c), over many doublings.** The jump of ρ̄ from stage to stage is an additive ε-term that could pile up over C·ln(1/σ) generations. It does not: ρ(u) is ½ of a mean of ρ̄ at places ≤ u, and ρ̄ at s is a mean of ρ near s/2. So the ε-term obeys E_new ≤ ½(E+CA), A the slope constant, and stays bounded. One line is missing.
* **Lemma 2⁺:** counts and slopes redone; stands once (d) is mended.
* **Lemma 5 with 𝒵 missing:** stands. For x ≠ x′ the conditions on x+y, x′+y, y, y−d are different coins, so ≥ νs values y remain. (B)'s Stability is used only for the ≤ e₀s atypical ones.
* **Lemma 2, table:** row 1 must start at z = g−1. For small z, C_\* must exceed H(8g) (about 80), since one full window could forbid all of row 1. All interval lengths are right (row 4 at z = 0.9T: exactly [0, 0.04T)).
* **Forgetting, ordinary stage:** 0.573 confirmed. Late in the draw, 5–10% of numbers and places left at random: 0.64–0.69. This agrees with the bound ν′c(x′)ι(x′)/m.
* The table of §1: every other row agrees with PATHLIKE 1.1 as corrected.

## 9. What the programs did

`corner_A.py` ([output](work_vanishing/corner_A.out)): 90 corners, g = 101, 201, 401, K = 40, 80, 600 to 1,000 paths; slots at random, all in one short run, all at the end of the path, all at odd positions, parity by path; three ways to choose among allowed slots. **No corner failed, with the page's rule or the mended one.** Checked exactly: numbers below the fronts used once, places filled or left open. `small_A.py` ([output](work_vanishing/small_A.out)): eigenvalues, ρ, the loss at single y.

*Not shown by them:* Lemma 3 at sizes where chance wins; any stage; any whole tree. *Not checked by me:* the proofs of the quoted theorems, Theorem SW, and (B) itself beyond what is used here.
