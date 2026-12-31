# A vanishing share of leaves: a start for every shape

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_vanishing_share.md) · builds on [PATHLIKE §1](PATHLIKE.md) and on [the leafy proof](../../notes/proofs/leafy_B_31dec.md) = **(B)** · program [`corner.py`](corner.py) · one writer, **unrefereed**, written as changes to (B), not as a clean page

## 0. What was found

> **Theorem V (unrefereed).** *For each Δ there is c > 0 such that every large enough tree with n nodes, all degrees at most Δ and at least n^(1−c) leaves is [graceful](../../GLOSSARY.md#graceful-labelling).*

* **Why it matters.** Trees with a fixed share of leaves are done ((B), **Proved**). [PATHLIKE Theorem 4](PATHLIKE.md) (unrefereed) goes to n/(ln n)^c leaves, and to n^(1−c) if one short path has very many branch nodes. Here that condition goes.
* **No loss is worse than a power of 1/λ** (§1), once two steps of (B) are replaced as in PATHLIKE 1.3 and 1.4. One gap there, and its mend: [referee report](../../tools/meet/referee/pathlike_A.md), item 1. Theorem V uses the mend.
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

λ = σ/8, η, ε, μ, ν, e₀, κ are powers; s₀ = ⌈σ^(−K₀)⌉ with K₀ large, so gains s^(−b) with b depending on Δ only beat all powers. If σ ≥ σ₀(Δ), quote (B). So σ is small.

| loss | power? |
|---|---|
| limit picture, orders η then ε; Lemmas 5, 6; fairness of the order; Theorem EGJ; repairs; C_a = C/κ | yes, as in PATHLIKE 1.1 (checked line by line) |
| Gronwall factor | yes: ∫dμ/(1−μ(1−η/C)) is a logarithm (PATHLIKE 1.3, stands) |
| forgetting, ordinary stage: near nodes Δ^D, D = γ ln s/(2 ln Δ) | the *rate* does not depend on λ, ε: in the limit picture without λ and ε the second eigenvalue of two steps is 0.57 (`corner.py`, D). The bound must be taken as ν′c(x′)ι(x′)/m (report, item 2). So c₂, c₃, c₄, a depend on Δ only |
| forgetting, last stage | not a power (1/ε² steps), **way round:** PATHLIKE Lemma 5 with the mend |
| the finish: τ, P_F, about 90 factors | yes: τ = n^(−c_F/200), c_F fixed by Δ, and λ^C ≥ n^(−c_F/1000) for c small. The product a_R of the reserve does not contain λ |
| the start: s₀² branch nodes on one path | not a power for round trees: **way round:** §§2–3 |

## 2. The corner from short paths

**Lemma 1 (supply).** *Let K = ⌈C₈ ln(1/σ)⌉. There is g ≤ σ^(−C), odd, g ≥ K, such that F₀ contains n^(1−Cc) paths of g+1 nodes each, any two at distance > 10, each with K branch nodes that have a neighbour outside the path.*
*Proof.* R: the tree of leaves and branch nodes, ≥ σn/2 nodes. Cut its stretches with more than C₁ inner nodes, C₁ = Δ^(9K+60)/σ, a power as K = O(ln(1/σ)). There are at most n/C₁+1 parts; those with fewer than σC₁/8 nodes of R hold at most a quarter or so of R together. In the other parts every node v of R starts a path with 2K+4 nodes of R (else the part has at most Δ^(2K+4) of them). Choose nodes v one after the other at R-distance > 4K+30: at least σn/(8Δ^(4K+32)) of them. The paths have at most (2K+4)(C₁+1) nodes. By the pigeonhole principle a share 1/(C ln(1/σ)) of them has a number of nodes in one range [ℓ, 2ℓ), ℓ even. One of two halves (overlapping if necessary, ℓ nodes each) has at least K inner branch nodes; use K of them. Put g = ℓ−1. ∎

**The zigzag.** Let T = mg/2 with T ≥ g^(10), T ≥ s₀³, still a power. Raw coordinates: low x is the number x, high x is N−x, place = sum. Take the numbers in the order low, high, low, …, each time the next one at that end that is not taken; put on them m paths one after the other, g nodes each. If no number was taken before, consecutive places are 0, 1, 2, …. *A place is jumped once for each new path, and once for each taken number that is passed; no other is.* Path starts do not change which number comes next. As g is odd, the branch nodes of a path are alternately mirrored, so slots are balanced between low and high.

**Rotation.** In two *random zones*, the numbers R₀ = (0.04T, 0.08T] and R = (0.55T, 0.6T], each path of g+1 nodes drops one random node, and its two parts are placed in exchanged order (second part first). *Each slot is then at each of the g positions with the same probability 1/g* (given that it was not dropped). There is one more jumped place per path. The dropped node stays free; like all neighbours of the start it becomes an end node much later.

**Slots.** In the random zones all K slots of a path are kept for §3. Elsewhere every second slot is *for the greedy rule*, the others are *stock*.

**Lemma 2 (greedy corner).** *There is an absolute K_* such that for K ≥ K_*, g ≥ K_*: every jumped place z < 1.1T can be filled by a side edge, so that the corner uses all numbers below T at both ends (up to ±0.001T) once, and all places below 2T(1±0.001) except the jumped ones ≥ 1.1T; and the cloud never meets the numbers in (0.55T, 0.82T) or above 0.95T; at most C_* cloud numbers lie in one window of g numbers.*

*Proof.* The rule for a jumped place z: take an unused greedy slot on x and put its far node on y = z−x at the other end, y free and ahead of both fronts, where

| z | far node y | so x runs over |
|---|---|---|
| g ≤ z < 8g | ≥ 3z/4 | the ≥ K/4 greedy slots with x ≤ g/4 of the first path (turn it round if needed) |
| 8g ≤ z < T/2 | ≥ 7z/8 | x ≤ z/8, less R₀ |
| T/2 ≤ z < 0.9T | in (z/2+0.03T, 0.55T] and ≤ z | an interval of length ≥ 0.07T, less R₀ |
| 0.9T ≤ z < 1.1T | in (0.82T, 0.95T) | (z−0.95T, z−0.82T), less R₀, less x < 0: length ≥ 0.04T |

*Number H(z) of jumped places below z.* There are at most 2z/g+1 path starts. A cloud number y made at place z′ is passed at place about 2y ≥ 3z′/2. So H(z) ≤ 2z/g+1+H(2z/3) for z < T/2, and H = 0 below g: H(z) ≤ 10z/g. From T/2 on each passing is ≥ 0.05T later than its making, at most 13 generations: H(1.1T) ≤ C·T/g.
*Choice.* A row offers at least cKz/g slots (first row K/4). Used slots spoil at most H(z), taken numbers y at most H(z) at each end, full windows of g numbers at most (H/C_*)·CK slots. For K, C_* large something is left.
*The two fronts* differ by at most the number of cloud numbers passed, ≤ CT/g ≤ 0.001T. *Different far nodes* are different nodes, since the paths are far apart and a tree has no cycle. ∎

*By number* (`corner.py`, A): g = 131 and 401, K = 120, 300 and 1600 paths, slots of three kinds (random; crowded at the two ends of the path; evenly spaced), 9 runs: every number and place exactly once in each. In the largest runs about 3,200 of 87,360 greedy slots are used.

**The last jumped places 𝓗,** z ≥ 1.1T, stay open for the moment. *Their number M is that of the path starts in the whole corner, less one or so:* nodes minus edges is the number of pieces. M ≤ 3T/g. By Lemma 2 they are
* 𝓗₁, z < 1.62T: only starts of paths (no cloud was there). Fixed places, and in R one random place per path;
* 𝓗₂, z ≥ 1.62T: starts, and places jumped because of the cloud in (0.82T, 0.95T). *They do not depend on the rotations in R:* the open places of R are filled only in §3, by far nodes beyond T.

## 3. The cloud beyond the corner looks like coin throws

**Why this is needed.** M/T is about 1/g. That is a power, but by no means below e₀. So Lemma 6 of (B) does not take these used numbers as "missing elements". But if they look random, everything is only thinned out evenly (§4). *The trouble:* z ∈ 𝓗 is fixed and so are slots; then the possible y = z−x can all lie in few remainders mod g. *The way out:* in y = z−x at least two of the three must be random. That is what the two zones are for.

**The densities.** u-coordinates as in (B) §1, now with T_l, T_h numbers used at the two ends and T_l+T_h in place of 2T. Let S be the stock. For number y at one end let

> ρ(y) = #{z ∈ 𝓗₁ : z−y ∈ R₀}/(2|R₀|) + #{z ∈ 𝓗₂ : z−y ∈ R}/(2|R|) + (1/|S|)Σ_{x∈S at the other end} ρ̄(x+y),

|R₀|, |R| counted at one end, and for a place in stage j: ρ̄ = ρ̄_j = (2/(κs_j))∫U(t/s_j)ρ(t)dt, the mean number of cloud numbers due in stage j per place. *This is a recursion from small to large y:* x+y = z means that y is ≥ z's level in u. *Stop* at s₁ = Tσ^(−K₁): beyond, ρ̄ := 0. In words: each cloud number met by stage j is made good by one place of stage j, which goes to a side edge from the stock with a far node further in.

*Properties.* (a) ρ = 0 for u < 0.015T: 𝓗₁ gives y ≥ 1.1T−0.08T, 𝓗₂ gives y ≥ 1.62T−0.6T. (b) The cloud ahead of a stage keeps its size M (up to a factor 1+o(1)). Each time a cloud number is passed, the new one is at a level at least twice as deep. So ρ ≤ CM/(T+y), and it halves with each doubling (`corner.py`, C: density × level stays between 1.10 and 1.24 from level 2T to 32T). (c) |ρ(y)−ρ(y′)| ≤ (C/g)·(|y−y′|/(T+y)+ε+g/T): the two zones give a slope C/(gT) (windows of g numbers hold at most C_* cloud numbers); the third term is a mean of a function that changes by O(ε/g) from stage to stage. (d) low and high agree up to C/g·(g/T), by the mirror rule. (e) Side edges needed in all: ≤ M(log₂(40s₁/T)+1) ≤ |S|/2, as |S| ≥ 0.4KT/g and K = C₈ln(1/σ), **with C₈ chosen after K₁. This is where the logarithm in K is needed.**

**Lemma 3.** *Throw independent coins: each number y with chance ρ(y) into 𝒴, each place z of stage j, s_j < s₁, with chance ρ̄_j into 𝒵. With probability near 1 (rotations and coins together) all but T^(1−b) of the places 𝓗 ∪ 𝒵 and of the numbers 𝒴 can be matched by different slots x, y = z−x, b > 0 absolute.*

*Proof.* Triples (z, x, y), x+y = z, opposite ends, y ∈ 𝒴; x from R₀ for z ∈ 𝓗₁, from R for z ∈ 𝓗₂, from S for z ∈ 𝒵. Weight w = 1/(q·ρ(y)), q the number of slots of the kind of x (both ends); triples with ρ(y) < T^(−1/4) are left out, which costs total weight ≤ CT^(3/4)σ^(−C).
*At z:* Σ over slots x of 1[z−x ∈ 𝒴]/(qρ(z−x)): mean 1, the coins of 𝒴 being independent of everything else.
*At y ∈ 𝒴:* (Σ_{z∈𝓗₁}1[z−y ∈ slots of R₀]/q₀+…)/ρ(y). In R₀ and R each number is a slot with the same chance K/(g+1), so the mean is 1 by the definition of ρ. Which are independent? 𝓗₁ and the slots of R₀: *yes*, as 𝓗₁ consists of fixed path starts and of places that depend on the rotations in R only. 𝓗₂ and the slots of R: *yes*, see §2; 𝓗₂ may depend on R₀, that does no harm. 𝒵 and S: coins against a fixed set.
*At a slot:* mean ≤ 3/4: M ≤ 3T/g against about 0.08KT/g slots in R₀; for S by (e).
*Concentration:* one coin or one rotation changes a sum by at most K terms; the numbers of terms are ≥ T/g³, and T ≥ g^(10). So all sums are right up to T^(−b), with probability near 1. Two elements determine the third. Keep each triple with probability T^(1/2)w ≤ 1 and use Theorem EGJ. ∎

**Finishing the start.** Places of 𝓗 left over (≤ T^(1−b)) *must* be filled: use the stock with x < 0.05T and any free y, ≥ cKT/g choices. Places of 𝒵 and numbers of 𝒴 left over are simply not used in advance. Then (a) and (b) of (B) §4.3, word for word: slots of the stock of depth ≥ s₀², T ≥ s₀³. Labels are thrown together with the coins of Lemma 3. So:

> **The start.** All places z < s₀ and all early numbers are used. Beyond: the numbers 𝒴 and places 𝒵, up to T^(1−b), and O(s₀) elements ≥ s₀²−1. Unused stock: ≥ K T/(10g) slots. The set B of placed nodes has at most σ^(−C) nodes.

## 4. Changes to (B), section by section

* **0.2.** Constants as in §1. New, in this order: K₁ (so that M/s₁ ≤ e₀²), C₈, K, g, T, s₁; then W, T₁ = (Δ|W|)⁴. All are powers of σ, so ≤ n^(Cc).
* **1.** T_l+T_h for 2T.
* **2.2, new: Lemma 2⁺.** *Lemma 2 holds with the wanted sums multiplied by 1−ρ(t) at numbers and 1−ρ̄_j at places,* if ρ changes by at most Cε over the stage. *Proof.* Start from (1−ρ̄_j) times the kernels of Lemma 2 and c⁺ = (1−ρ)c·(1+const.), the constant making ∫c⁺ = (1−ρ̄_j)∫c. The counts agree by the definition of ρ̄_j. At outer numbers multiply the kernels by (1−ρ(x))/(1−ρ̄_j). All sums are now wrong by a factor 1+O(ε), piecewise Lipschitz. Two slopes as in (c), the core as in (e): corrections ≤ C_λε, small against μ_λ. ∎
* **3.** Two more coins: "in 𝒴", "in 𝒵". *Typical* as before; "x has label j and is not in 𝒴" is one condition.
* **4.** §§2, 3 replace Lemma 4′ and the path P. In 4.4: |W| ≤ C|B|, X₀ has ≥ σn/(C|W|) nodes, t₀ = √s₀ makes the error of the leaf share small against σ.
* **5.** Lemma 5: a square uses only the places x+y and x′+y; with random places missing there are still ≥ νs such y by (T), extended to 𝒵. Lemma 6: X, Z differ in ≤ e₀s elements from *numbers with label j not in 𝒴*, *places due not in 𝒵*; start from the kernels of Lemma 2⁺ divided by (1−ρ)(1−ρ)(1−ρ̄_j).
* **6.** Lemma 7 with the bound of the report, item 2; Lemma 8 with PATHLIKE 1.3.
* **7.** *Point 2 of the state* becomes: besides 𝒴, 𝒵 at most C_at^(1−a)+e₀²t elements of [t, 2t] are used in advance. After s₁ the cloud is just "used in advance": M ≤ e₀²s₁. (B) needs t^(1−a) here only to be below a small power times t: the surplus is then ≤ Ce₀²s, and the kept leaves of point 5 lose in the mean a share Ce₀²/ν < ½. What the *steps of one stage* spoil is still s^(1−c₄) against s^(1−a). *The count of 7.1* is unchanged; stage j lacks as many places as numbers because of 𝒵 and 𝒴, up to s^(2/3). *Point 5 for j = 0:* from the stock.
* **8.** M, s₁ ≤ n^(Cc), so at most n^(1−a) elements are used in advance. PATHLIKE Lemma 5, with the densities of reserve and loose sets put into the ideal law of Lemma 3 (report, item 1). New c₃, c₄ for this stage only; c_F last.

*Choice of c:* everything above needs σ^C ≥ n^(−b), C, b depending on Δ only. ∎ (unrefereed)

## 5. Does the fan give the start?

**No, not at the size needed.** Its J paths have up to 4J+1 nodes for T = 2J(J+1) places: bare paths of length about √(8T). Stages by chance need T = σ^(−C) with a large C, while the stretches are about 1/σ on average. So the fan reaches T ≈ σ^(−2) in such trees. By PATHLIKE Lemma 2 and 1.6 no arrangement of *bare* paths does better. It is needed, and is the right shape, where a stretch of length ≥ n^b exists and branch nodes are too few: the few-leaves case. In Theorem V no case is left for it.

## 6. Where to attack

1. **§3, independence.** 𝓗₂ does not see the rotations of R, 𝓗₁ does not see those of R₀. In particular Lemma 2: no cloud in (0.55T, 0.82T), and open places of R (1.1T ≤ z < 1.2T) filled only beyond T.
2. **§3, (b) and (e):** the cloud keeps its size, and the stock lasts to s₁. K is a constant times ln(1/σ): both Lemma 1 (Δ^K a power) and (e) (K beats the number of doublings) need exactly this.
3. **Lemma 2⁺** and Lemma 5 with 𝒵 missing; property (c) of ρ.
4. **§4, 7:** e₀²t in place of t^(1−a) in point 2.
5. The mend of PATHLIKE 1.4.

**What the program does not show.** It checks the corner exactly, and the rotation. The evenness in §3 it shows only roughly: far numbers per remainder mod g, least and most against the mean, are 0.98 and 1.03 for zone R, but 0.43 and 1.76 for zone R₀ at 1600 paths (about 19 slots per remainder, so chance alone gives such a spread; at 300 paths it is 0.01 to 2.2). Lemma 3 needs T far larger. No stage, and no whole tree, was run.

**What stops it below n^(1−c).** c is tiny and not computed. With n^(1−c) leaves, c fixed and not small, there is no scale at which chance beats the losses. That is [PATHLIKE §2](PATHLIKE.md).

**Credit.** Method: those of (B). The logarithm in the exponent and "one step is enough": PATHLIKE. The start from short paths with side edges was not found in our notes; no literature search was made for it.
