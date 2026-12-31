# A vanishing share of leaves: a start for every shape

**Status: Theorem V is Proved (set by the helm, 31 Dec 2026). The proof to read is [`vanishing_B.md`](../../notes/proofs/vanishing_B.md)** (reader B; passed by [a fresh reader](../../notes/proofs/vanishing_fresh_31dec.md)). This page is the writer's earlier version 2: one of its steps is false as written (the low/high balance in §3), and it is kept as a record.

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_vanishing_share.md) · builds on [PATHLIKE §1](PATHLIKE.md) and on [the leafy proof](../../notes/proofs/leafy_B_31dec.md) = **(B)** · program [`corner.py`](corner.py) · **version 2**, after [referee A](../../tools/meet/referee/vanishing_A.md) (version 1: Lemma 3 broke in the zone R₀; what changed: §7) · one writer, **version 2 unrefereed**, written as changes to (B), not as a clean page

## 0. What was found

> **Theorem V (Proved; see the status line above).** *For each Δ there is c > 0 such that every large enough tree with n nodes, all degrees at most Δ and at least n^(1−c) leaves is [graceful](../../GLOSSARY.md#graceful-labelling).*

* **Why it matters.** Trees with a fixed share of leaves are done ((B), **Proved**). [PATHLIKE Theorem 4](PATHLIKE.md) (unrefereed) goes to n/(ln n)^c leaves, and to n^(1−c) if one short path has very many branch nodes. Here that condition goes.
* **No loss is worse than a power of 1/λ** (§1), once two steps of (B) are replaced as in PATHLIKE 1.3 and 1.4. One gap there, and its mend: [report](../../tools/meet/referee/pathlike_A.md), item 1; passed by referee A. Theorem V uses the mend.
* **The new step is the start** (§2, §3). It is put together from very many *short* paths, each with about C·ln(n/L) branch nodes; every tree with so many leaves has them. The far ends of side edges are used before their turn, but in a pattern that looks like coin throws, and such a pattern does the later stages no harm.
* **The fan** ([PATHLIKE Lemma 6](PATHLIKE.md)) does not supply this start (§5).

**Words.** ((B)'s words are kept: low, high, place, slot, stage, label, typical, kept leaf.)

| handle | plain meaning | example |
|---|---|---|
| σ | min(L/n, ½); "power": between σ^C and σ^(−C), C depending on Δ only | |
| zigzag | go through the free numbers from both ends inwards, by turns low, high, low, …; consecutive nodes of a path sit on consecutive numbers of this list | low 0, high 0, low 1, high 1: places 0, 1, 2 |
| jumped place | a place the zigzag does not use: at the start of a new path, or because a number was already taken | path 1 ends on high 1, path 2 starts on low 2: place 3 |
| side edge | the edge from a branch node on the path to its third neighbour; the *far node* | branch node on low 0, far node on high 3: place 3, filled |
| cloud | the far nodes' numbers that lie ahead of the zigzag or of the stage | high 3 above |

*Smallest example of the trick:* path A = low 0, high 0, low 1, high 1, with a side neighbour f of the node on low 0; path B = low 2, high 2. The edges have places 0, 1, 2 and 4. Put f on high 3: place 3. All places 0–4 once, with two separate pieces. Bare paths cannot go on like this (PATHLIKE 1.6); side edges can.

## 1. The one-page judgement

λ = σ/8, η, ε, μ, ν, e₀, κ are powers; s₀ = ⌈σ^(−K₀)⌉ with K₀ large, so gains s^(−b) with b depending on Δ only beat all powers.
*Order of the choices:* Δ → λ, η, ε, ν, e₀ as powers → K₁ → C₈ → K → C₁ → g → K₀, T → s₁ → W, T₁ → c_F → c. K₀ comes after K₁: ρ near s₁ must be ≥ T^(−1/4) (§3). If σ ≥ σ₀(Δ), quote (B). So σ is small.

| loss | power? |
|---|---|
| limit picture, orders η then ε; Lemmas 5, 6; fairness of the order; Theorem EGJ; repairs; C_a = C/κ | yes, as in PATHLIKE 1.1 (checked line by line) |
| Gronwall factor | yes: ∫dμ/(1−μ(1−η/C)) is a logarithm (PATHLIKE 1.3, stands) |
| forgetting, ordinary stage: near nodes Δ^D, D = γ ln s/(2 ln Δ) | the *rate* does not depend on λ, ε: in the limit picture without λ and ε the second eigenvalue of two steps is 0.57 (`corner.py`, D). The bound must be taken as ν′c(x′)ι(x′)/m (report, item 2). So c₂, c₃, c₄, a depend on Δ only |
| forgetting, last stage | not a power (1/ε² steps), **way round:** PATHLIKE Lemma 5 with the mend |
| the finish: τ, P_F, about 90 factors | yes: τ = n^(−c_F/200), c_F fixed by Δ, and λ^C ≥ n^(−c_F/1000) for c small. The product a_R of the reserve does not contain λ |
| the start: s₀² branch nodes on one path | not a power for round trees: **way round:** §§2–3 |

## 2. The corner from short paths

**Lemma 1 (supply).** *Let K ≥ C₈ ln(1/σ) be even, as small as possible. There is g ≤ σ^(−C), odd, g ≥ K, such that F₀ contains n^(1−Cc) paths of g+1 nodes each, any two at distance > 10, each with K branch nodes that have a neighbour outside the path.*
*Proof.* R: the tree of leaves and branch nodes, ≥ σn/2 nodes. Cut its stretches with more than C₁ inner nodes, C₁ = Δ^(9K+60)/σ, a power as K = O(ln(1/σ)). There are at most n/C₁+1 parts; those with fewer than σC₁/8 nodes of R hold at most a quarter or so of R together. In the other parts every node v of R starts a path with 2K+4 nodes of R (else the part has at most Δ^(2K+4) of them). Choose nodes v one after the other at R-distance > 4K+30: at least σn/(8Δ^(4K+32)) of them. The paths have at most (2K+4)(C₁+1) nodes. By the pigeonhole principle a share 1/(C ln(1/σ)) of them has a number of nodes in one range [ℓ, 2ℓ), ℓ even. One of two halves (overlapping if necessary, ℓ nodes each) has at least K inner branch nodes; use K of them. Put g = ℓ−1. ∎

**The zigzag.** Let T = mg/2 with T ≥ g^(10), T ≥ s₀³, still a power. Raw coordinates: low x is the number x, high x is N−x, place = sum. Take the numbers in the order low, high, low, …, each time the next one at that end that is not taken; put on them m paths one after the other, g nodes each. If no number was taken before, consecutive places are 0, 1, 2, …. *A place is jumped once for each new path, and once for each taken number that is passed; no other is.* Path starts do not change which number comes next. 

**Order of the paths, and two sorts of slots.** All of this is fixed from the tree alone, before any rotation. As g is odd, consecutive paths start at different ends. So a slot at an odd position is low in one path and high in the next.
* In each path, half of the slots at odd positions and half of those at even positions are *greedy*, the others are *stock* (rounded up for odd, down for even ones).
* The first path is one with ≥ K/2 slots in its first half (turn it round if needed). The others are ordered by their number of slots at odd positions.

Then **in every run of consecutive paths the numbers of low and high slots of each sort differ by at most CK**: the difference is an alternating sum of a monotone sequence.

**Rotation.** Two *random zones* R₀ and R are sets of consecutive paths, **given by the paths' places in the order, not by numbers**: those paths k with kg/2 between 0.041T and 0.049T, and between 0.561T and 0.609T. Their numbers lie in (0.04T, 0.05T] and (0.56T, 0.61T], since numbers taken by far nodes shift a path by at most CT/g. In the zones each path of g+1 nodes drops one random node, and its two parts are placed in exchanged order (second part first). *Each slot is then at each of the g positions with the same chance 1/(g+1).* There is one more jumped place per path. The dropped node stays free; like all neighbours of the start it becomes an end node much later. All K slots of these paths are kept for §3.

*Which jumped places are filled now:* all those that come before the path number k₀ = ⌈1.1T/g⌉ in the order. The later ones stay open.

**Lemma 2 (greedy corner).** *There are absolute K_\*, C_\* such that for K, g ≥ K_\* all jumped places before path k₀ can be filled by side edges, so that*
* *the corner uses all numbers below T_l, T_h at the two ends once, |T_l−T_h| ≤ C and T_l = T(1±C/g), and all places below T_l+T_h−1 except the open ones;*
* *no far node lies in (0.04T, 0.05T], in (0.54T, 0.82T], or above 0.95T; and at most C_\* lie in one window of g numbers;*
* *at the first and last path of each zone the two fronts differ by at most C.*

*Proof.* For a jumped place z take an unused greedy slot on x and put its far node on y = z−x at the other end, y free and ahead of both fronts, where

| z | far node y | so x runs over |
|---|---|---|
| g−1 ≤ z < 8g | ≥ 3z/4 | the ≥ K/4 greedy slots with x ≤ g/4 of the first path |
| 8g ≤ z ≤ 0.04T | ≥ 7z/8 | x ≤ z/8 |
| 0.04T < z ≤ 0.06T | in [0.6z, 0.04T] | [z−0.04T, 0.4z], length ≥ 0.004T, below R₀ |
| 0.06T < z < T/2 | ≥ 7z/8 and > 0.05T | x ≤ z/8 and < z−0.05T, less R₀ |
| T/2 ≤ z < 0.9T | in (z/2+0.03T, 0.54T] and ≤ z | length ≥ 0.05T after taking out R₀ |
| 0.9T ≤ z ≤ 1.1T+CT/g | in (0.82T, 0.95T) | (z−0.95T, z−0.82T), less x < 0, less R₀: length ≥ 0.06T |

**From z ≥ Cg on the ends alternate:** the far nodes go by turns to the low and to the high end.

*Number H(z) of jumped places below z.* At most 2z/g+1 path starts. A far node made at place z′ is passed at place ≥ 1.2z′ less the difference of the fronts, which is ≤ H(z) ≤ 0.01z. So H(z) ≤ 2z/g+1+H(z/1.19) for z < T/2, and H = 0 below g−1: H(z) ≤ Cz/g. From T/2 on each passing is ≥ 0.05T later than its making, so at most 13 generations: H ≤ CT/g in all.
*Choice.* Each end offers ≥ cKz/g slots, by the order of the paths (first row: K/4 in all). Used slots spoil ≤ H, taken numbers ≤ H at each end, full windows ≤ (H/C_\*)·CK slots. For C_\*, then K, large something is left.
*The fronts.* Their difference is that of the numbers of far nodes passed at the two ends. The far nodes ≤ 0.04T are exactly those made for z ≤ 0.06T, those ≤ 0.54T exactly those made for z < 0.9T: beginnings of an alternating sequence. The first are all passed before the zone R₀ starts, the second before path k₀ and before R (≥ 1.12T) start, all of them before the end. *The far nodes* are different nodes and not adjacent, since the paths are far apart and a tree has no cycle. ∎

*By number* (`corner.py`, A; new program for the new rule): g = 131 and 401, K = 40, 60, 120, 1000 and 6000 paths; slots at random, crowded at the two ends, or by parity (many paths with all slots at odd or all at even positions). In all 9 cases every number and every place is used once, no far node is where it should not be, |T_l−T_h| ≤ 16 at T up to 393,000, and low and high stock slots differ by at most 88 in every beginning.

**The open places 𝓗.** *Their number M is that of the path starts in the whole corner, less one or so:* nodes minus edges is the number of pieces. M ≤ 3T/g.
* 𝓗₁: starts of paths before place 1.62T (the bound set by place in the order), and in R one random place per path. No far node is passed there.
* 𝓗₂: the later ones: starts, and places jumped because of the far nodes in (0.82T, 0.95T).

**What depends on what.** This is the point where version 1 was wrong.
* *The numbers that the paths of R₀ take* are fixed before the first rotation there: no far node is passed in R₀. So each number of R₀ is a slot with chance exactly K/(g+1), and one rotation moves only the K slots of its own path. The same for R.
* *𝓗₁ does depend on the rotations in R₀, but only by a shift.* The first node of path k is on place kg−1+q (with the node before it), q the number of far nodes passed before R, both ends together. So for fixed q, 𝓗₁ is a function of the rotations in R. q has at most CT/g values.
* *𝓗₂ does not depend on the rotations in R:* the places jumped in R stay open, and no far node of Lemma 2 comes from them. It may depend on R₀.

*By number:* with other rotations in R₀ only, 𝓗₁ is shifted as a whole (by −48 to 62) in all 9 cases; with other rotations in R only, 𝓗₂ is the same. *When the zones were set by numbers and not by the order of the paths, in an earlier form of the program (not kept), the shift was not a single one in 3 of 9 cases:* then other paths fall into R. So this detail matters.

## 3. The cloud beyond the corner looks like coin throws

**Why this is needed.** M/T is about 1/g. That is a power, but by no means below e₀. So Lemma 6 of (B) does not take these used numbers as "missing elements". But if they look random, everything is only thinned out evenly (§4). *The trouble:* z ∈ 𝓗 is fixed and so are slots; then the possible y = z−x can all lie in few remainders mod g. *The way out:* in y = z−x at least two of the three must be random. That is what the two zones are for.

**The densities.** u-coordinates as in (B) §1, now with T_l, T_h numbers used at the two ends and T_l+T_h in place of 2T. Let S be the stock; from here on R₀, R also stand for the numbers the zones take. For number y at one end let

> ρ(y) = #{z ∈ 𝓗₁ : z−y ∈ R₀}/|R₀| + #{z ∈ 𝓗₂ : z−y ∈ R}/|R| + (1/|S|)Σ_{x∈S at the other end} ρ̄(x+y),

z−y at the other end, |R₀|, |R| counted at both ends; and for a place in stage j: ρ̄ = ρ̄_j = (2/(κs_j))∫U(t/s_j)ρ(t)dt, ρ the mean of the two ends: the mean number of cloud numbers due in stage j per place. *This is a recursion from small to large y:* x+y = z means that y is ≥ z's level in u. *Stop* at s₁ = Tσ^(−K₁): beyond, ρ̄ := 0. In words: each cloud number met by stage j is made good by one place of stage j, which goes to a side edge from the stock with a far node further in.

*Properties.* (a) ρ = 0 for u < 0.005T: 𝓗₁ gives y ≥ 1.1T−0.05T, 𝓗₂ gives y ≥ 1.62T−0.61T. (b) The cloud ahead of a stage keeps its size M (up to a factor 1+o(1)). Each time a cloud number is passed, the new one is at a level at least twice as deep. So ρ ≤ CM/(T+y), and it halves with each doubling (`corner.py`, C: density × level stays between 1.10 and 1.24 from level 2T to 32T). (c) |ρ(y)−ρ(y′)| ≤ (C/g)·(|y−y′|/(T+y)+ε+g/T): the two zones give a slope C/(gT) (windows of g numbers hold at most C_* cloud numbers); the third term is a mean of a function that changes by O(ε/g) from stage to stage. *The ε-terms do not pile up:* ρ is ½ of a mean of values ρ̄, and ρ̄ a mean of ρ; so in (c) the ε-term E of one doubling gives at most ½(E+C/g) in the next. (d) **Low and high agree up to C/T at each y (in u).** First two parts: the zones take the same numbers at both ends up to C, the open places are the same, and T_l−T_h ≤ C; each shift by C changes O(1) terms of 1/|R₀|. Third part: by the order of the paths and Abel summation the difference is ≤ CK·(C/g)/|S| ≤ C/T. So in a stage at s the two ends lose equally many numbers up to Cs/T ≤ e₀²s. (e) Side edges needed in all: ≤ M(log₂(200s₁/T)+1) ≤ |S|/2, as |S| ≥ 0.4KT/g and K = C₈ln(1/σ), **with C₈ chosen after K₁. This is where the logarithm in K is needed.**

**Lemma 3.** *Throw independent coins: each number y with chance ρ(y) into 𝒴, each place z of stage j, s_j < s₁, with chance ρ̄_j into 𝒵. With probability near 1 (rotations and coins together) all but T^(1−b) of the places 𝓗 ∪ 𝒵 and of the numbers 𝒴 can be matched by different slots x, y = z−x, b > 0 absolute.*

*Proof.* Triples (z, x, y), x+y = z, opposite ends, y ∈ 𝒴; x from R₀ for z ∈ 𝓗₁, from R for z ∈ 𝓗₂, from S for z ∈ 𝒵. Weight w = 1/(q·ρ(y)), q the number of slots of the kind of x (both ends); triples with ρ(y) < T^(−1/4) are left out.
*At z:* Σ over slots x of 1[z−x ∈ 𝒴]/(qρ(z−x)): mean 1, the coins of 𝒴 being independent of everything else.
*At y ∈ 𝒴:* (Σ_{z∈𝓗₁}1[z−y is a slot of R₀]/q₀+…)/ρ(y), with q₀ = K|R₀|/(g+1) in place of the real number of slots (they differ by a factor 1±T^(−b)). *First part:* fix q and the rotations in R. Then 𝓗₁ is fixed, and only the rotations in R₀ are random: the mean is the first part of ρ. It fails with probability ≤ exp(−T^b); add over all q and y. So it holds for the true q. *Second part:* fix the rotations in R₀, so 𝓗₂; only those in R are random. *Third part:* coins of 𝒵 against a fixed set.
*At a slot:* mean ≤ 3/4: M ≤ 3T/g against ≥ 0.015KT/g slots in R₀; for S by (e).
*Concentration:* one coin changes a sum by one term, one rotation by at most K terms (each slot of its path meets one z). So the first two parts are right up to C(g/T)^(1/2)·ln T, small against ρ(y) ≥ T^(−1/4), as T ≥ g^(10). All sums are right up to T^(−b), with probability near 1. *Left out:* total weight ≤ (T+s₁)T^(−1/4) = T^(3/4)σ^(−C), and K₀ is chosen after K₁. Two elements determine the third. Keep each triple with probability T^(1/2)w ≤ 1 and use Theorem EGJ. ∎

**Finishing the start.** Places of 𝓗 left over (≤ T^(1−b)) *must* be filled: use the stock with x < 0.05T and any free y, ≥ cKT/g choices. Places of 𝒵 and numbers of 𝒴 left over are simply not used in advance. Then (a) and (b) of (B) §4.3, word for word: slots of the stock of depth ≥ s₀², T ≥ s₀³. Labels are thrown together with the coins of Lemma 3. So:

> **The start.** All places z < s₀ and all early numbers are used. Beyond: the numbers 𝒴 and places 𝒵, up to T^(1−b), and O(s₀) elements ≥ s₀²−1. The two ends are alike up to e₀²s at each scale s. Unused stock: ≥ K T/(10g) slots. The set B of placed nodes has at most σ^(−C) nodes.

## 4. Changes to (B), section by section

* **0.2.** Constants as in §1. New, in this order: K₁ (so that M/s₁ ≤ e₀²), C₈, K, g, T, s₁; then W, **T₁ = (Δ|W|+2s₁)⁴**, so that all numbers used by the start are ≤ T₁^(1/4) in size when nodes next to B are placed (7.2). All are powers of σ, so ≤ n^(Cc).
* **1.** T_l+T_h for 2T.
* **2.2, new: Lemma 2⁺.** *Lemma 2 holds with the wanted sums multiplied by 1−ρ(t) at numbers and 1−ρ̄_j at places,* if ρ changes by at most Cε over the stage. *Proof.* Start from (1−ρ̄_j) times the kernels of Lemma 2 and c⁺ = (1−ρ)c·(1+const.), the constant making ∫c⁺ = (1−ρ̄_j)∫c. The counts agree by the definition of ρ̄_j. At outer numbers multiply the kernels by (1−ρ(x))/(1−ρ̄_j). All sums are now wrong by a factor 1+O(ε), piecewise Lipschitz. Two slopes as in (c), the core as in (e): corrections ≤ C_λε, small against μ_λ. ∎
* **3.** Two more coins: "in 𝒴", "in 𝒵". *Typical* as before; "x has label j and is not in 𝒴" is one condition.
* **4.** §§2, 3 replace Lemma 4′ and the path P. In 4.4: |W| ≤ C|B|, X₀ has ≥ σn/(C|W|) nodes, t₀ = √s₀ makes the error of the leaf share small against σ.
* **5.** Lemma 5: a square uses only the places x+y and x′+y; with random places missing there are still ≥ νs such y by (T), extended to 𝒵. Lemma 6: X, Z differ in ≤ e₀s elements from *numbers with label j not in 𝒴*, *places due not in 𝒵*; start from the kernels of Lemma 2⁺ divided by (1−ρ)(1−ρ)(1−ρ̄_j).
* **6.** Lemma 7 with the bound of the report, item 2; Lemma 8 with PATHLIKE 1.3.
* **7.** *Point 2 of the state* becomes: besides 𝒴, 𝒵 (up to s₁) at most C_at^(1−a) elements of [t, 2t] are used in advance, and those left of the start: ≤ CT^(1−b), and beyond s₁ the cloud, M ≤ e₀²s₁. So always ≤ C_at^(1−a)+e₀²t. (B) needs t^(1−a) here only to be below a small power times t: the surplus is then ≤ Ce₀²s, and the kept leaves of point 5 lose in the mean a share Ce₀²/ν < ½. What the *steps of one stage* spoil is still s^(1−c₄) against s^(1−a). **In 7.1 take ⌈λ|Z|/2⌉ waiting leaves with low and with high parent,** not ⌈λκs/2⌉: |Z| is now about (1−ρ̄_j)κs, and Lemma 2⁺ wants this number. *The count of 7.1* is unchanged; stage j lacks as many places as numbers because of 𝒵 and 𝒴, up to s^(2/3). *Point 5 for j = 0:* from the stock.
* **8.** M, s₁ ≤ n^(Cc), so at most n^(1−a) elements are used in advance. PATHLIKE Lemma 5, with the densities of reserve and loose sets put into the ideal law of Lemma 3 (report, item 1). *Ideal numbers m₀, M₀, θ₀ are fixed from the densities before the coins;* the real ones differ by O(n^(1−a/2)), which goes into the second correction. New c₃, c₄ for this stage only; c_F last.

*Choice of c:* everything above needs σ^C ≥ n^(−b), C, b depending on Δ only. ∎ (unrefereed)

## 5. Does the fan give the start?

**No, not at the size needed.** Its J paths have up to 4J+1 nodes for T = 2J(J+1) places: bare paths of length about √(8T). Stages by chance need T = σ^(−C) with a large C, while the stretches are about 1/σ on average. So the fan reaches T ≈ σ^(−2) in such trees. By PATHLIKE Lemma 2 and 1.6 no arrangement of *bare* paths does better. It is needed, and is the right shape, where a stretch of length ≥ n^b exists and branch nodes are too few: the few-leaves case. In Theorem V no case is left for it.

## 6. Where to attack

1. **§2, "what depends on what",** and its use in Lemma 3 (sum over q). Read this first.
2. **Lemma 2:** row 3 (far nodes squeezed below 0.04T), alternation together with the order of the paths, the fronts at the zones.
3. **(d):** low and high; and (b), (e): the stock lasts to s₁.
4. **Lemma 2⁺**, and §4, 7.

**What the program does not show.** Lemma 3 at sizes where chance wins. Pairs (open place, slot) per remainder mod g, least and most against the mean: 0.98 and 1.02 for zone R at 6000 paths, but still 0.71 to 1.36 for zone R₀ (about 22 slots per remainder); at 1000 paths as bad as 0.07 and 3.55. No stage and no whole tree was run.

**What stops it below n^(1−c).** c is tiny and not computed. With n^(1−c) leaves, c fixed and not small, there is no scale at which chance beats the losses. That is [PATHLIKE §2](PATHLIKE.md).

**Credit.** Method: those of (B). The logarithm in the exponent and "one step is enough": PATHLIKE. The start from short paths with side edges was not found in our notes; no literature search was made for it.

## 7. What changed from version 1

Referee A's five mends, attacked by me before use; numbers as in [the report](../../tools/meet/referee/vanishing_A.md).

| mend | verdict | in the text |
|---|---|---|
| 1. R₀ short, no far node in it | holds; gives exactly the independence that was missing | table in Lemma 2 |
| 2. 𝓗₁ depends on R₀ by a shift q; add over q | holds **only if the zones are fixed by the order of the paths** (or if one adds over the shifts of both ends separately). With zones set by numbers, "q, both ends together" does not fix which paths are in R | §2, rotation and "what depends on what" |
| 3. halves by parity, order by parity, alternating ends | holds; the order is fixed from the tree, so it does not touch the rotations; the alternation acts only through q and 𝓗₂. The fronts agree at the zones because the far nodes concerned are beginnings of the sequence | §2; (d) |
| 4. ⌈λ\|Z\|/2⌉ waiting leaves | holds | §4, 7 |
| 5. T₁ with s₁ | holds; harmless | §4, 0.2 |
