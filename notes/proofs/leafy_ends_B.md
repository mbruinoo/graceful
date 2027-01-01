# Leaves at every end: Theorem Q, and pieces of caterpillar: Theorem P⁺ (reader B, 31 Dec 2026)

**Result of the deciding read.** **Theorem Q holds, as changed:** the frame (balance law, rows, cut, end) is that of [`PENDANT.md`](../../src/blurred/PENDANT.md) §7; the step that repaired the sums, which rested on a computer check, is replaced by a new one **by hand**. So Q now needs no computation and nothing from [`WEAVE_SHORT.md`](../../src/blurred/WEAVE_SHORT.md). **Theorem P⁺ holds,** with the [referee](../../tools/meet/referee/leafy_ends_A.md)'s three clarifications and no change of argument. All readers are AI models; no mathematician has read this. **Status of Theorem P⁺: Proved** (1 Jan 2027, set by the acting helm: referee A and reader B passed it, no argument changed). **Status of Theorem Q: Proved** (1 Jan 2027, set by the acting helm: two earlier passes, reader B's new proof, and a [fresh reader](leafy_ends_fresh_1jan.md) who found no step that breaks and added words). *Because the argument for Q is changed (list in §8), a fresh reader has to follow for Q; not for P⁺.*

T is a tree; T′ is what is left when some of its leaves are taken away, with at least one edge. A **special node** is a node of T′ that is an end (leaf) of T′, or has three or more neighbours in T′, or lost a leaf. A **stretch** is a path of T′ between two special nodes with none inside.

> **Theorem Q.** *For every m there is a number K_m such that: if T′ has at most m stretches, each with at least K_m edges, then T has an α-labelling. So it is graceful.* Any number of leaves may have been taken away at any nodes, at all ends too.

In particular: take away **all** leaves of T; if at most m stretches are left, each of at least K_m edges, T is graceful.

![a tree with leaves at the centre and all four ends; the same tree on the number line; three rows of numbers](../../figures/leafy_ends.png)

*Top: a small real tree (labelled by a solver). Bottom: the idea: two ends and the centre stand in three different rows, each at the place where its leaves can be slipped in.*

*Method and prior work.* Rows and strands: [`weave_B.md`](weave_B.md) (W§) and [`pendant_B.md`](pendant_B.md), both **Proved**, used as given. Leaves at node 0 and at the first node above the gap of an α-labelling: Chen, Lu, Yeh 1997; further credits in `pendant_B.md`.

**Words** (besides those of W§1)

| handle | plain meaning | example |
|---|---|---|
| excess e | (number of neighbours in T′) − 2 | end −1; node with 4 neighbours +2 |
| *hat* of a sum s | s−q | in a plain stage the hats are 0, …, w−1 |
| cell | three neighbouring digits in base 3: a **nine-digit** (0…8, the two lower ones) and above it a **mark** (0…2) | 22 = 4+9·2: nine-digit 4, mark 2 |
| *split* of p | a pair (x, y), 0 ≤ x, y ≤ 8, x+y = 4+p | p = 0: (0,4), …, (4,0) |
| *base edge* | an edge that may stand in a base stage (Lemma 1) | |
| κ | carry, always −1, 0 or 1 | |
| T, U | ordinary nodes with 0 edges up and 2 down; with 2 up and 0 down | |
| *name* | place in a row, counted so that the split point is q | |

## 1. Base stages

Let **w = 3^(3t+2)**, q = (w−1)/2. A number 0 ≤ x < w has t cells and above them one **top** nine-digit. The **mark** of x is the list of its t marks.

**Table.** Each of these five permutations x → y of 0, …, 8 (written y(0)y(1)…y(8)) has the sums x+y equal to 4, …, 12, once each:

> 738620514, 862714053, 746185023, 748501623, **783146052**.

With a permutation its inverse and its mirror image (x, y) → (8−x, 8−y) have the property too. *Together they contain all 61 pairs (x, y) with 4 ≤ x+y ≤ 12.* (Up to these exchanges there are 19 pairs; go through the five rows.) So **every split of every p can be used.** Two are named: φ = 783146052, with φ(4) = 4 and cycles (0 7 5 6)(1 8 2 3)(4); and τ = 867201534 (both digits −1), with τ(8) = 4. *(Fresh reader: φ is the fifth row. τ is **not** among the five rows, their inverses or mirror images; it has the property itself: its sums are 8, 7, 9, 5, 4, 6, 11, 10, 12. So below read "from the table" as "from the table, or τ"; Lemma 1 uses nothing but the property.)*

**Lemma 1.** *Give every mark a rule: for each cell and for the top one permutation from the table (or an inverse or a mirror image). Let θ add 1 (mod 3) at the marks and follow, at the nine-digits, the rule of the mark of x. Then θ is one to one from {0,…,w−1} to itself and the sums x+θ(x) are q, …, 3q, once each.*

*Proof.* The marks of x and θ(x) determine each other and give the rule; so θ is one to one. At a mark x_j+θ(x)_j−1 is 0, 2, 1 for x_j = 0, 1, 2, that is −x_j mod 3, in {0,1,2}; at a nine-digit x+y−4 is in 0…8. So these numbers are the digits of the hat of the sum, without carries. Its marks give the mark of x, this the rule, and the rule with the nine-digits of the hat gives x. So the w hats are different, in 0…w−1. ∎

A stage of this kind is a **base stage**. An edge (x, y) is a base edge if y = x+1 at the marks and each pair of nine-digits is a split. *A base stage can be chosen to contain any given base edges, as long as those with the same mark have the same rule; all other marks may follow any rule.* The hat of a sum has a mark: minus that of x.

## 2. One exchange

Given hats A, B, H, with **G := B+H−A**, all four in 0…w−1. We look for six base edges **with hats B, H, y, s, r, m**, written (x₁,y₁), …, (x₆,y₆), such that *exchanging lower ends* gives

| taken out | put in |
|---|---|
| B = (x₁,y₁), H = (x₂,y₂) | (x₁,y₂) with hat **y**, (x₂,y₁) with hat **m** |
| y = (x₃,y₃), s = (x₄,y₄) | (x₃,y₄) with hat **A**, (x₄,y₃) with hat **r** |
| r = (x₅,y₅), m = (x₆,y₆) | (x₅,y₆) with hat **s**, (x₆,y₅) with hat **G** |

Ends do not change. The sums y, s, r, m are taken out once and put in once. *So all in all the hats A, G come in, B, H go out.* The numbers y, s are to be chosen; m = B+H−y and r = y+s−A.

**Carries.** We go through the digits from below. Each of the six new sums y, m, A, r, s, G has a carry κ_y, …, κ_G into the present digit. The *raw* value of a new sum at a digit is (upper digit)+(lower digit)−4 at a nine-digit, −1 at a mark; it must be: digit + 9·(new carry) − κ, or with 3 in place of 9. Raw values are in −4…12 and −1…3, so carries stay in {−1,0,1}. G needs no attention: the sum of two new sums is that of the two old ones, digit by digit.

**Lemma 2 (nine-digits).** *Two hats with digits p, p′ are split and lower ends exchanged. The raw values (i, j) that can occur are exactly the whole numbers with i+j = p+p′ and |i−j| ≤ 16−|p−4|−|p′−4|.*
*Proof.* The upper digit x of a split of p runs through an interval with middle (p+4)/2 and half-length 4−|p−4|/2. With x, x′ the raw values are p′+(x−x′) and p−(x−x′). ∎

**Lemma 3 (marks).** *At a mark one can go on if and only if* **κ_m+κ_r ≡ κ_y+κ_s (mod 3).** *Then, with the digits of A, B, H at this mark,*
> y ≡ −B−H+κ_y, m ≡ −B−H+κ_m, s ≡ −y−A+κ_A, r ≡ −y−s+κ_r, *so* **y−m ≡ κ_y−κ_m, r−A ≡ κ_r−κ_A, s−G ≡ κ_s−κ_G.**

*If all carries are 0 and A, B, H have the same digit d here, then y, m, s, r, G are d too and all new carries are 0.*
*Proof.* A base edge with hat digit p has x ≡ −p, y−1 ≡ −p, so exchanging gives −p−p′. This is the first line; the condition left is s ≡ −r−m+κ_s. Put in r, then m, s and y: r+m+s−κ_s ≡ κ_r−y+m−κ_s ≡ κ_r+κ_m−κ_y−κ_s. The differences follow from new sums in the same exchange. Last: the splits are (0,1), (2,0), (1,2) for d = 0, 1, 2, and the raw values are 0, 2−1 = 1, 1+1 = 2 = d. ∎

**Lemma 4 (always onwards).** *Whatever the carries into a nine-digit and whatever the digits of A, B, H there, one can choose so that after it κ_m+κ_r ≡ κ_y+κ_s (mod 3).*

*Proof.* A prime means the new carry. Put T = B+H+κ_y+κ_m (−2…18) and α = A−κ_A−κ_r. By Lemma 2 the choice is: digits y, m, s, r and new carries with

* (1) y+9κ_y′ + m+9κ_m′ = T, and |(y+9κ_y′−κ_y)−(m+9κ_m′−κ_m)| ≤ 16−|B−4|−|H−4|;
* (2) y+s−(r+9κ_r′) = α+9κ_A′, and |y+s−2(r+9κ_r′)| ≤ 14−|y−4|−|s−4|;
* (3) |r+m−2(s+9κ_s′)| ≤ 14−|r−4|−|m−4|.

(14 in place of 16 pays for the 2κ_r and 2κ_s that are left out.)

**Main choice.** *κ_y′ = κ_m′ = κ_r′ = κ_s′ = 0, y+m = T, δ := s−r ≡ α−y (mod 9) with |δ| ≤ 4.* For δ ≥ 0 let s = 4+⌈δ/2⌉, r = 4−⌊δ/2⌋. (2) says |y−s+2δ|+|y−4|+s−4 ≤ 14: for y ≥ 4 the larger side is 2y+2δ−8 ≤ 14, else 2δ ≤ 14 or 2s−2y−2δ ≤ 14. (3) says |s−m+δ|+4−r+|m−4| ≤ 14: for m ≤ 4 it is 2δ+8−2m ≤ 14, for m ≥ 4 it is 2δ ≤ 14; on the other side m−2s+4+|m−4| ≤ 8. *So it works unless δ = 4 and (y = 8 or m = 0).* Turning over (every digit p → 8−p, every carry changes its sign): for δ < 0 it works unless δ = −4 and (y = 0 or m = 8). (1) holds if |y−m| ≤ 6, as its right side is ≥ 8.
* **2 ≤ T ≤ 14:** y = ⌊T/2⌋, m = T−y are in 1…7. Done.
* **T ≤ 1:** here B+H ≤ 3, so the right side of (1) is 8+B+H; with κ_y′ = −1, κ_m′ = 0 and y ≥ 6 the left side is at most 2·4+B+H. So (1) holds for y = 6, 7, 8, m = T+9−y ≥ 0. Two further choices:
  * **(a)** y ≥ 7, m ≤ 4, s ∈ {6,7,8}, r ∈ {0,1,2}, κ_r′ = 1, κ_s′ = −1. (2): 18−y−s+2r ≤ 14−(y−4)−(s−4). (3): 18+r+m−2s ≤ 14−(4−r)−(4−m), as s ≥ 6. α ≡ y+s−r.
  * **(b)** y = 6, m ≤ 4, m ≥ 1, r = 8, s ∈ {1,…,4}, κ_r′ = −1, κ_s′ = 0. (2): 6+s+2 ≤ 14−2−(4−s). (3): |8+m−2s| ≤ 14−4−(4−m) = 6+m. α ≡ 7+s, so 8, 0, 1, 2.
  * In (a): 1+0 ≡ −1−1. In (b): −1+0 = −1+0.

| T | choice |
|---|---|
| 1 | main with (y,m) = (0,1); it fails only for δ = −4, α ≡ 5: then (a) with y = 8, m = 2, s = 6, r = 0 |
| 0 | main with (0,0); fails only for α ≡ 4, 5: (a) with y = 8, m = 1, s = 6, r = 1 or 0 |
| −1 | α = 3,…,7: (a) with y = 8, m = 0, s−r = α+1. α = 8,0,1,2: (b) with m = 2 |
| −2 | α = 2,…,6: (a) with y = 7, m = 0, s−r = α+2. α = 8,0,1,2: (b) with m = 1. α = 7: y = m = 8, κ_y′ = κ_m′ = −1, else main with δ = −1 (B = H = 0, both raw values 0) |

* **T ≥ 15:** turn over. ∎

**Lemma 5 (clean digits).** *Suppose at a nine-digit B+H = A+4, or A ∈ {3,4,5} and 6 ≤ B+H ≤ 10. Then for all carries coming in one can choose so that κ_y, κ_m, κ_A, κ_r, κ_s are all 0 afterwards.* We then do so and call the digit clean.

*Proof.* Main choice with 1 ≤ y ≤ 7, 1 ≤ m = T−y ≤ 7 and δ = α−y, |δ| ≤ 4; then κ_A′ = 0. So y has to lie in [max(1,T−7), min(7,T−1)] and in [α−4, α+4]. *First case:* T = A+4+n, α = A−n′, |n|, |n′| ≤ 2. Lower ends 1, A+n−3, A−n′−4; upper ends 7, A+3+n, A−n′+4; each lower one is at most each upper one (0 ≤ A ≤ 8). *Second case:* α+4 ≥ 5, α−4 ≤ 3, so y = 3, 4, 5 are allowed, and 4 ≤ T ≤ 12. ∎

**Lemma 6 (unequal carries).** *Let all carries into a nine-digit be 0. For each of the three demands κ_y ≠ κ_m, κ_r ≠ κ_A, κ_s ≠ κ_G (afterwards): if the digit of A is given, digits for B and H can be found, and if the digit of H is given, digits for A and B, so that the demand can be met together with the condition of Lemma 3.*

*Proof.* With carries 0 the bounds 14 in (2), (3) are 16, so what was shown holds. Turning over, we may take A ≥ 4, or H ≤ 4.
* **P:** B, H with B+H = T ≤ 3; y = 8, m = T+1, κ_y′ = −1, κ_m′ = 0; s = max(6, A+1), r = s−A−1, κ_r′ = 1, κ_s′ = −1: choice (a), for 3 ≤ A ≤ 7, with κ_A′ = 0. So κ_y ≠ κ_m and κ_r ≠ κ_A.
* **y, m:** A = 4…7: P. A = 8: B = H = 0, y = 6, m = 3, s = 0, r = 7, κ_y′ = −1, κ_s′ = 1, others 0: raw values y: −3, m: 3; A: 6+0−7 = −1 = 8−9; (2): 8 ≤ 16−2−4; (3): |10−18| ≤ 16−3−1. H ≤ 3: P with B = 0, A = 3. H = 4: B = 0, A = 2, y = 6, m = 7, κ_y′ = −1; s = 4, r = 8, κ_r′ = −1, κ_s′ = 0: raw r is −1, raw A is 11 = 2+9; (1): 10 ≤ 12; (2): 12 ≤ 14; (3): 7 ≤ 9.
* **r, A:** A = 4…7: P. A = 8: B = H = 2, main choice with y = 1, m = 3: α−y = 7, δ = −2, κ_A′ = −1, κ_r′ = 0. H given: A = 8, B = max(H,2)−H, y = 1, in the same way (1 ≤ m ≤ 7).
* **s, G:** main choice with κ_A′ = 0, κ_s′ = 0 and B+H < A: then G = B+H−A < 0, κ_G′ = −1. A ≥ 4: B+H = A−1, y = ⌈A/2⌉, m = ⌊A/2⌋−1. H = 3, 4: A = H+1, B = 0. H ≤ 2: A = 4, B = 3−H. ∎

## 3. Repairing the sums

**Lemma 7.** *Let r, f be fixed and t large. Let a base stage be given, F a set of at most f of its edges, some of which are taken out. Let a₁,…,a_r be missing sums and b₁,…,b_r sums that are there once too often. Suppose*
1. *Σa_l = Σb_l; the hats of all a_l, b_l are between 0.41w and 0.59w, and |a_l−b_l| ≤ 0.03w;*
2. *each a_l is the sum of an edge of F that was taken out;*
3. *call two marks **far** if they differ in at least t/10 cells, **near** if they agree in all cells but the lowest t/100: the marks of the b_l (of their hats) are far from each other and from those of F; two edges of F have far marks, or near marks and the same rule.*

*Then at most 4r exchanges (§2) in the same stage give all sums as wanted. No end is changed, no edge of F is touched.*

*Proof.* If r = 1, a₁ = b₁. Let r ≥ 2. From here on numbers are hats.

**The order.** Number the pairs so that all partial sums of the b_l−a_l stay within ±0.03w (after a positive sum take a negative one, and so on). Choose at random: z_l near a_l (closer than w/(1000r)), w₁, …, w_R near 0.5w (closer than 0.001w), R = 2r, w₀ := w_R, and β near 0.5w. Consider the pairs (A, H)

> J₁, …, J_r = (a_l, z_l), J_(r+1), …, J_(2r) = (z_l, b_l); after each J_j the **spacer** W_j = (w_j, w_(j−1)).

In this order J₁, W₁, J₂, W₂, … do 2R exchanges, *each with its A, H, and with B = the G of the one before*; the first has B = β. As Σ(H−A) = 0, the last G is β. Altogether the a_l come in, the b_l go out, and nothing else changes. All B stay within 0.05w of 0.5w; so all A, B, H have the top nine-digit 3, 4 or 5 (3/9 to 6/9). By Lemma 5 the top digit is clean; there the carries end with 0, so y, m, r, s are in 0…w−1. By Lemma 4 every exchange can be carried through all cells.

*What has to be shown: all edges taken out have marks different from each other and from those of F.* Then Lemma 1 gives a base stage that contains them (an exchange changes the rule only of its own six marks; this changes partners, but no sums and no ends used), and all are edges that are still there.

**The random numbers** have their top nine-digit and a fixed number of highest cells fixed; all lower cells are independent and uniform. Go through the cells from below. *When the lower cells are known, so are all carries in the sums that form the B's, and the digits of the z_l, w_j, β in the next cell are still free.*

**(N)** *A proper, non-empty run of neighbouring exchanges in the cyclic order has Σ(H−A) ≠ 0 as a form in the z's and w's, with coefficients ±1.* Spacers of the run give w_(j−1)−w_l, which is not 0 unless all spacers are in it. If no w is left: either the run has one J only, or its complement does. A single J contains one z once. ∎(N) *A run of neighbouring J's that is not all of them also contains some z exactly once:* the two halves with z_l are r apart, so a run shorter than r has no pair, and in one longer than r the complement has none; one of length r has one half for every l.

**Two exchanges can be clean at the same time.** *For two different exchanges E, E′, whatever the digits of the given numbers a_l, b_l and the carries: the nine-digits of the random numbers in the cell can be chosen so that both are clean.*
* A single J: with A = a take H = 4, B = a; with H = b take A = 4, B = 8−b. A spacer: 4, 4, 4. All are clean by Lemma 5.
* *Not neighbours:* the difference of the two B's is a sum over the run between them. Two J's: it contains w_(j−1)−w_(j′−1), used by neither. A J and a spacer: it contains again two different w's, one of which the spacer does not use (else they are neighbours). Two spacers W_i, W_j, i < j: it contains J_(i+1), …, J_j, not all J's, so a single z. So both B's can be given any digits (β moves both), after the A's and H's are chosen.
* *Neighbours.* The second B is the G of the first, B+H−A+c with a known carry c. J, then spacer: J as above gives G = 4+c; the spacer has B = 4+c, H = 4−c, A = 4. Spacer, then J: the spacer has B = H = 4, A = 4+c, so G = 4; then J has B = 4 and A = H = its given digit. All clean.

The marks in the cell are then still free. After a clean nine-digit the marks of the new sums are exact:

> (E) y ≡ m ≡ −B−H, s ≡ B+H−A ≡ G, r ≡ A.

**Every pair of edges gets different marks.** Fix a pair. We show: *in at least t/50 cells (or pairs of neighbouring cells), whatever happened below, the two marks differ there with probability at least p₀,* where p₀ > 0 depends on nothing (fewer than ten random digits are asked for). So the probability that they are equal everywhere is at most (1−p₀)^(t/50), and as the number of pairs is bounded, some choice works if t is large.

*Up to (E)* each edge is, in marks, one of: a B; an item A or H; −B−H.
* *An item and a B, an item and −B−H, B and −B−H,* of the same or of different exchanges; *and each B or −B−H against F:* β moves the B's by 1 and the −B−H by −1, all others not at all. So the difference takes all values.
* *Two different B's* (s counts as the B after it): their difference is that of a proper run, (N).
* *−B−H and −B′−H′, E before E′:* H summed over E⁺, …, E′ minus A summed over E, …, E′⁻ (⁺, ⁻: the next, the one before) must not be 0. From J_j to W_l: w_(j−1) is left; from J_j to J_l: w_(j−1)−w_(l−1); from W_j to J_l: −w_(l−1); from W_j to W_l: the J_(j+1), …, J_l, which contain a single z.
* *Two different items, or an item and F:* one is random, or both are given; then by 2. and 3. they differ in t/10 cells; or an a_l is compared with an edge of F near to it: see r, A below.
  *(Fresh reader, three additions.*
  *(i) Two edges r of J_l and J_l′ whose given numbers a_l, a_l′ are near each other: condition 3 allows this, and the list does not have it. In two neighbouring cells as under "r, A" below, make both exchanges clean in the lower cell, J_l with equal marks of A, B, H, J_l′ with unequal ones (so that the rule asks nothing of it). In the upper cell J_l gets the digits for r ≠ A and J_l′ is clean; this is possible, as J_l and J_l′ are not neighbours and so their B's are free of each other. Then r_l ≠ a_l = a_l′ = r_l′ there. In Lemma 12 the case does not occur: at most one edge taken out for a ladder, the one at q, has constant marks.*
  *(ii) Where both are given, the exchange must really be clean, so that r ≡ A. The rule at the end of this proof asks for Lemma 6 only after a clean cell with equal marks; so take the cell before too, and let the marks of A, B, H be unequal in it. The same before a pair of cells used for a demand. That costs more prescribed digits and three neighbouring cells for two; t/50 is still enough.*
  *(iii) In all other lines of the list (E) is not needed: by Lemma 3 the marks of y, m, s, r are always the forms of (E) plus constants known once the nine-digits are chosen, and a form that is not constant is not constant after such a shift.)*

In each case make the exchanges concerned clean and then choose the marks.
*What (E) leaves equal:* y and m of one exchange; s and the B after it; r and its A (the A is a z or w that is also the H of another exchange, or an a_l, near to edges of F). Take two neighbouring cells, not among the lowest t/100. Lower cell: clean, with the marks of A, B, H equal; possible, as only one of A, H is given. *(Fresh reader: take B+H = A+4 there; then the nine-digit of G is 4 plus carries, so κ_G is 0 too, and Lemma 6 applies to s, G.)* By Lemma 3 all carries are 0 after it. Upper cell: digits as in Lemma 6 for the demand; then the marks differ by Lemma 3. ∎

(The rule in each cell: Lemma 6, if the cell before was clean with equal marks and the digits are as there, the demand going by the number of the cell mod 3; else clean if possible; else Lemma 4.)

## 4. Windows: the split point and the balance law

A **window** has rows 0, …, M; edges join neighbouring rows. Row 0 is the last row of the fan (W§4), so q has no edge up. Leave the lost leaves out. Row i has W_i numbers, stage i (rows i to i+1) D_i edges; places in a row count from 0. A_i is the first number of row i, F_i the number of edges used before stage i, A_i′ the first free number on the other side, that is of row i+1. Stage i has the right places if and only if its sums (place)+(place) are o_i, …, o_i+D_i−1, once each, with the **split point o_i := F_i−A_i−A_i′**. The last row is in balance if o_M = q.

Each row has at most one special node; r_i is its excess, 0 if there is none. It has one edge up and r_i+1 down. All others have two edges. Let D₋₁ = w−1, ε₋₁ = 0, **ε_i = r₀+…+r_i**, v_i = 1+ε_i.

**Lemma 8.** *W_i = (D_(i−1)+D_i−r_i)/2 and o_i = (D_(i−1)+ε_(i−1))/2. If the special node of row i stands at place o_i and its edges down go to row i+1, it can be given any number c of lost leaves, and nothing else changes.*
*Proof.* Row i has D_(i−1)+D_i = 2W_i+r_i ends. o₀ = q = (w−1)/2 (W Lemma F). F grows by D_i, and of the two starts that of row i's side by W_i; so o_(i+1) = o_i+D_i−W_i = o_i+(D_i−D_(i−1)+r_i)/2. *Leaves:* put them at places 0, …, c−1 of row i+1 and move its other nodes up by c. New sums: o_i, …, o_i+c−1; all others of stage i go up by c. In stage i+1 all sums go up by c, and so does o_(i+1) (c more edges, the starts unchanged); a special node there moves with it. Later F and one start are larger by c. ∎

For row i let **X_i = Σ(1−(edges up))·(place)** over its ordinary nodes: ΣT−ΣU; X₀ = q.

**Lemma 9.** *If all special nodes stand at their split points, X_M = −½Σ_(i<M) v_iD_i (for W_M = w, ε_(M−1) = −1).*
*Proof.* Adding the sums of stage i in two ways:
X_(i+1) = X_i + ½W_i(W_i−1)+½W_(i+1)(W_(i+1)−1)+r_io_i−D_io_i−½D_i(D_i−1). (∗)
Add up over i; as W₀ = W_M = w, row i < M contributes W_i(W_i−1)−(D_i−r_i)o_i−½D_i(D_i−1). Put in Lemma 8, D = D_i, D′ = D_(i−1), ε = ε_i, ε′ = ε_(i−1), r_i = ε−ε′:
= −½(1+ε)D+[g(D′)−g(D)]+[h(ε)−h(ε′)], g(x) = x²/4−x/2, h(x) = x²/4+x/2.
The brackets add up to g(w−1)−g(w)+h(−1)−h(0) = −(2w−3)/4−1/4 = −q, which cancels X₀. ∎

**Lemma 10 (rows).** *Let a set of special nodes have total excess −1 and at least one e > 0; each node has a side. They can be put into different rows ≥ 2, nodes on one side into rows of one parity, on the other side of the other, with Σe·(row) = 0.*
*Proof.* Let "row ≡ side+a". Mod 2, Σe·row ≡ Σe·side+a: choose a so that it is even. There are 1+Σ_(e>0)e ends. Give all ends but one, and all nodes with e = 0, different rows between 2 and some S; the nodes with e > 0 different rows larger than S plus the total of those end rows; the last end the row Σ_(e>0)e·row − Σ(other end rows). It has the right parity and is > S. It is not the row of a node with e > 0: if there is one such node, with e = 1, it is that row minus one end row; otherwise it is larger than the largest of them, since one more such row already outweighs the end rows. ∎

**Lemma 11 (numbers of edges).** *For these rows let M = (last row used)+3. There are D_i = w+δ_i, 0 ≤ i < M, with δ_i ≥ 0 bounded in terms of the rows, all W_i whole, X_M = 0, o_M = q, W₀ = W_M = w, and o_i ≥ q, W_i−(o_i−q) ≥ w, W_i ≥ w.*
*Proof.* v₀ = v₁ = 1; v_i = 0 from the last row used on; Σ_(i<M)v_i = M+Σ_l r_l(M−l) = 0. W_i whole means δ_(i−1)+δ_i ≡ r_i; so take δ_i ≡ v_i (mod 2) for all i; δ₀ = 1, δ_(M−1) = 0, and for the others δ_i ≥ C := max|ε|+max|e|+2. We need Σv_iδ_i = 0. This sum is even (≡ Σv_i² ≡ Σv_i). Some v_i < 0, 1 < i < M−1. Raise this δ_i by an even number until the sum is ≤ 0, then δ₁ by an even number until it is 0. *Room:* o_i−q = (δ_(i−1)+v_(i−1))/2, W_i−(o_i−q)−w = (δ_i−v_i)/2, W_i−w = (δ_(i−1)+δ_i−r_i)/2; for i = 0: 0, 0, 0. o_M = (w−1)/2. ∎

## 5. Filling a window

**Lemma 12.** *Let special nodes as in Lemma 10 be given, with rows and D_i as there, and let t be large. Then the stages can be filled so that every special node stands at o_i with one edge up and (neighbours in T′)−1 down, every other node has two edges (in row 0: those of the fan above it counted), the last row is in balance with w nodes with one edge each; and the pieces are: one for each special node, containing no other one, with as many strands as the node has neighbours in T′; and arcs. No cycle.*

*Proof.* "Bounded" means bounded in terms of the rows. "Generic" means: with probability tending to 1 as t → ∞; there is a bounded number of such events.

**T and U.** In rows 1, …, M−1 choose T_i, U_i, |T_i|−|U_i| = W_i−D_(i−1), ΣT_i−ΣU_i = X_i; X_i is at most a bounded multiple of w. A bounded number, at least 5 of each, with all places between 0.40w and 0.44w: enough T's a little larger than the U's or the other way round. All but one U of the row are random (their highest cells and top digit fixed, all lower cells independent and uniform); the last U is computed. In rows 0 and M there are none, as X_M = 0.

**What stage i needs.** In stage i the *names* in row i are place−(o_i−q); row i+1 keeps its places as names. Then the wanted sums are q, …, 3q+δ_i, and by Lemma 11 both rows contain the names 0, …, w−1. Start with a base stage (default rule below). Compared with it:
* row i: one edge more at each T_i, at each other name (−j, or ≥ w), r_i more at q if r_i > 0, one more at q if i = 0; one fewer at each U_i, and at q if r_i = −1;
* row i+1: one more at each U_(i+1) and each place ≥ w; one fewer at each T_(i+1).

In both rows "more" minus "fewer" is δ_i (count the ends).

**Direct edges.** For j = 1, …, δ_i choose x near 0.75w at random and put in **(x, 3q+j−x): its sum is one of the δ_i new ones, exactly.** Now also x and 3q+j−x have one edge too many. So in each row we have as many "one too many" as "one too few".

**Ladders.** Pair them. From a place x₀ with one too many to a place x_n with one too few go by random ordinary places x₁, …, x_(n−1), 3 ≤ n ≤ 60, each step at most 0.02w. *For each l < n take out the base edge (x_l, θ(x_l)) and put in (x_(l+1), θ(x_l)).* Then x₀ has one edge fewer, x_n one more, the others are unchanged, and so are the lower ends. In row i+1 the same with the lower ends. *The rule for these edges* is the default one, but at the top the digits x, y add up to 8 (a split of 4). So all sums taken out have a hat between 4w/9 and 5w/9, and each sum put in differs from its partner by at most 0.02w. (An end at q: the default edge at q has the top digits 4, 4.)

So Lemma 7 has to repair a bounded number of pairs, a_l = x_l+θ(x_l), b_l = x_(l+1)+θ(x_l). Σa_l = Σb_l by (∗). *Condition 3.* F contains the edges taken out for the ladders and those of the "ways up" below. In marks, with known carries, the hats of the former are −x (upper ladder), 1−y (lower ladder), with x the place left; those of the b_l are x_l+x_(l+1), or y_l+y_(l+1)+1, up to a constant. For the lower end of a direct edge y₀ ≡ 1−x₀ up to a borrow. A difference of two of these is a form in at most four random places. It is not 0 mod 3: every sum b_l contains a random place x_(l+1) or x_l that the other one lacks or has with another coefficient (x_l+x_(l+1) against −x_l is 2x_l+x_(l+1); against −x_j it has three plus signs; y₀+y₁ against x₀ leaves y₁). A computed U is replaced by the others of its row, of which some do not occur. So in each cell, whatever stands below, the two marks differ with probability ≥ 2/3; generic: in more than t/10 cells. The exception is an edge at q (an end): its marks are constant, 1 1 … 1; it follows the default rule, and only marks of special nodes' ways up can be near to it.

**Default rule in stage l.** At marks +1 as always. Number the cells 0, 1, 2, …; group Γ_l has the cells ≡ l mod M+1, l = 0, …, M. *In the cells of Γ_l: τ. In all others and at the top: φ.* So the cells of **Γ_M** always have φ.

**Ways up.** From each special node go up to row 0; from each U go up by both edges. *Claim: apart from the first step from a U these are base edges, with the default rule or the first step's own; they meet no T, no other U, no other special node, no name −j or ≥ w; they end in row 0 at different places ≠ q, no two of them in the same arc of the fan.*

*A special node in row i.* Its place is q+(bounded). Going up through stage l takes the digit 4 to 8 in Γ_l (as τ(8) = 4) and leaves it at 4 elsewhere; a digit ≠ 4 stays ≠ 4 later, as φ only leaves 4 fixed. Marks go down by 1 in each step. *Renaming* adds a bounded number in each row. In a cell with nine-digit 4 the value is 4, 13 or 22, so a carry or borrow stops there; there is a cell of Γ_M among any M+1 neighbours. So all renamings together touch only a bounded number of lowest cells; let "high" mean above these. **In row l < i the high cells of Γ_l, …, Γ_(i−1) have digits ≠ 4, all other high cells have 4, and all marks in high cells are equal.**
 – So in row l it is not at a bounded distance from q (cells of Γ_l), 0 or w (cells of Γ_M). It meets no special node, no new name. Marks of T, U and ladder places are random, so generic far from constant ones.
 – Two special nodes, rows i > i′: in row l ≤ i′ they differ in the high cells of Γ_(i′).
 – *Arcs.* x, x′ in row 0 are in one arc if P(x)+P(x′) = w−2 (W§4). Then P(x′) is w−1−P(x), whose base-3 digits are 2−P(x)_j, minus 1. The borrow ends at the lowest digit of x that is not 1; there is one in the first high cell of Γ₀ at the latest (nine-digit ≠ 4). Above, x′_j = −x_j. In Γ_M the way has nine-digit 4, so its partner 8, and no way of a special node has 8 there.
 – If its mark is that of the edge at q taken out for an end, both follow the default rule; it is another edge.

*A U in row i.* One edge up is its base edge; the other goes to the upper end of the base edge at y_(n−1), the last random place of the ladder that ends at U. From there on: marks U−1, U−2, … and y_(n−1)−1, …, up to renaming, whose carries generic end soon. All forms U−U′, U−y, U−const and U+y−const, … are not 0 mod 3, and places of different rows are independent. So generic all these marks are far from each other, from those of T, U, ladders, special nodes' ways, new names, and in row 0 no two are partners. *(A computed U: as before.)*

All edges of these ways belong to F in Lemma 7; their marks are far from those of the edges taken out and of the b_l, or near and with the default rule, by the same forms. So the exchanges do not touch them. Lemma 7 now gives all sums as wanted, stage by stage; the stages are independent.

**Pieces.** Take away, for each U, one of its two edges up. Then each node has at most one edge up; each piece is a tree with one top, which is an arc of the fan, or a T, or q in row 0. Now give the edges back. The edge of a U joins the two pieces to which its two ways up lead, and these are pieces of two different arcs of the fan. By the claim each arc of the fan is reached by the ways of at most one U or one special node. So *two* arcs are joined by one U, and neither is joined to anything else: no cycle; no special node in such a piece. Pieces with top T or q contain no U and no special node. Two special nodes are in different pieces. In a tree Σ(degree−2) = −2; nodes in row M have degree 1, special ones e+2, all others 2. So a piece with a special node has e+2 strands, any other piece two: an arc. ∎

## 6. Proof of Theorem Q

If T′ has two ends, T is a caterpillar and has an α-labelling (Rosa 1967). Let T′ have three or more. N′ is the number of edges of T′. *Lost leaves are not counted in any length, number of edges or number of strands.* We follow W§§6–9.

**1. Cut** one edge of a longest stretch H of T′, so λ_H ≥ N′/m. Each of the two parts contains one end of H; every other stretch is in one part. A part with V nodes of T′ has V−1 edges and half the cut one: total excess 2(V−1)+1−2V = −1. At least one part has a node with three neighbours; call it the first.

**2. Width.** There are finitely many sets of special nodes with excesses and sides, for given m. Fix rows and D_i for each, and one w = 3^(3t+2) ≥ 40m² for which Lemma 12 holds for all of them.

**3. A part with a branch node:** the fan, started on the side that suits a in Lemma 10, then the window of Lemma 12 with all its special nodes. All are on their right sides (rows alternate).

**4. A part without:** its special nodes are one end z and perhaps nodes with two neighbours that lost leaves. The fan, with z at the free place q of its last row, on z's side; z gets its lost leaves by Lemma 1 of `pendant_B.md` (one plain stage if there are none). For each other node a row with this node at q on a strand of an arc (the same lemma, a = b = 0), before it K or K+1 plain stages, whichever gives the right side (K as in W§2).

**5. What is there:** the last row is in balance with w strands; for each special node one piece, with one strand for each of its stretches (for H: its half), and arcs. This is "Result" in W§7.

**6. Number of edges.** The first part then gets s rows W5.3, with K plain stages before each. Without them the two parts have U₀ edges, a number fixed by w, the special nodes, their sides and the cut. A row 5.3 has 2w+2 edges. As w is odd, one s with 0 ≤ s < w gives U₀+2s ≡ N′ (mod w). So N′ = U+Rw, U ≤ B, with B depending on m only.

**7. Side of the second part** (turned over by W Lemma T, which holds for any beginning that ends in a row in balance). Its sides are all right or all wrong. The nodes of T on this side of the cut, lost leaves included, are V nodes with V−1 edges and one half: their degrees add up to 2V−1, so an odd number of them have odd degree. The number of high nodes of odd degree is ≡ N, the number of edges of T, both in T and in what is built. If all were wrong, it would have the other parity.

**8. The long part and the end** are W§§8–9 word for word, for T′: they use the pieces of item 5, U ≤ B, that H is a longest stretch, w ≥ 40m², at most m stretches, and N′ ≥ 3K_m (there are at least three stretches). Put K_m = w(1250mD+50B+300) with D = K+2. *H has at least w/m−6m+5 ≥ 34m+5 strands in each stage; every other stretch gets its length exactly, H the rest.*

**9. Lost leaves** are in their rows (item 4) or put into the windows (Lemma 8). If the last special node of a window is in row i, row i+1 is moved up, and M = i+3. So row M is untouched, and in balance.

All places 0, …, N−1 are used once and the numbers of both sides without a gap; the graph is T′ with its lost leaves. As in W§9 this is an α-labelling of T. ∎

**What the proof gives beside the statement**
* *Theorem 8 with leaves anywhere:* with no leaf lost it is Theorem 8 for m stretches (weaker constant); any numbers of leaves may be added at any nodes that are far apart, ends included.
* *No computation.* All tables are on this page. The program of §9 only repeats them.
* *Not a narrow w.* K_m is explicit in principle, but w is 3 to a multiple of log(number of edges changed)/p₀, and p₀ (about ten prescribed digits) is tiny. Only the dependence is better than before: t grows like the *logarithm* of the number of changed edges, where the old proof wanted one window of digits for every demand. A bound for real use needs hand patterns.
* A window needs only the total excess −1 and one node with e > 0. So it can be built for any such set of nodes, whatever their degrees.

## 7. Theorem P⁺

A **cluster** is a path u₀, …, u_H of T′, H ≥ 0, all of whose nodes have two neighbours in T′ (*inner*), or that begins with an end u₀ of T′, all others having two (*end cluster*). Lost leaves may be at any of its nodes. In "special node" put *cluster* for *node with at most two neighbours that lost a leaf*; stretches are the paths between clusters, branch nodes and ends.

> **Theorem P⁺.** *Theorems P and P2 of [`pendant_B.md`](pendant_B.md) hold with inner clusters in place of leafy nodes with two neighbours and end clusters in place of brooms, if all clusters together have at most λ/10,000,000 edges, λ ≥ 90,000·√N′ being the length of the shortest stretch.*

*Example.* A spider with long legs: somewhere inside one leg twelve neighbouring nodes with 3, 0, 50, 1, 1, 2, 0, 0, 300, 4, 1, 6 added leaves, and a piece of this kind at one end.

**Lemma C.** *For every k ≥ 2 there is a plain stage θ with θ(q) = q.*
*Proof.* k = 2: 562847031 (sums 5, 7, 4, 11, 8, 12, 6, 10, 9). k = 3: 14 12 15 16 11 17 10 24 25 23 26 7 8 **13** 21 19 5 22 20 18 3 9 2 6 4 0 1 (sums 14 13 17 19 15 22 16 31 33 32 36 18 20 26 35 34 21 39 38 37 23 30 24 29 28 25 27). For other k cut the digits into blocks of two, and one of three if k is odd, and use these in the blocks. In a block of M numbers the sums are (M−1)/2+0, …, (M−1)/2+(M−1), once each; so the totals are q, …, 3q, once each. All blocks of q are middle ones. ∎

**Lemma D.** *Let the place q of a row in balance be that of u₀. Then H+1 stages lead to a row in balance, u_j standing at main position q of row j and going on down from u_H, whatever the numbers c_j of lost leaves. All other strands go to fixed positions.*
*Proof.* Stage j: q → i, 0 ≤ i < c_j (sums q, …, q+c_j−1) and p → c_j+θ(p) (sums q+c_j, …, 3q+c_j). The next row starts at A′ with c_j finished leaves, its main part at A′+c_j; the other side goes on at A+w; F has grown by w+c_j. So F+w+c_j = (A′+c_j)+(A+w)+q: the main part is in balance. ∎

*Proof of Theorem P⁺.* That of P and P2 (`pendant_B.md` §§3–6), with these changes. **H is now the number of edges of all clusters,** and T′ with each cluster drawn together to one node is what is counted in §4 there (m, n, L).
* **Inner cluster:** a row for one node with two neighbours, but of (its edges)+1 stages. It uses one strand and one begins in it: t = 1, and all its stages are fixed maps, as the batches ask. It may be laid either way round. *The strand of u₀ goes up and round its arc; the one below u_H goes down. The first belongs to the stretch at u₀, the second to that at u_H.* u₀ is put on its right side, then all of the cluster is.
* **End cluster:** in place of a broom, as centre z or as z₂. u₀ stands at the free place q of the fan and has no edge up; there is one strand, from u_H. Lemma D holds from there as well.
* **Sizes** (without lost leaves; each cluster stage has w edges). h := 13w+2H. The first part has at most 10.9w+H ≤ h stages. A cap has at most 2(w+1+H) ≤ h edges, the strand below u_H of z₂ at most 2. V ≤ 17w ≤ 2h. First part ≤ 1.02w(10.9w+H), second ≤ w²/2+(H+3)w; so **U ≤ 1.02wh+w²** as before. *(With an end cluster the second part alone can have more than w² edges.)*
* **R ≥ 1000h** follows from N′/w ≥ 1001.02h+w, for which N′/w ≥ 13,015w+2,003H is enough. As N′ ≥ 15,625w², 13,015w ≤ 0.833·N′/w. As w < 720N′/λ, N′/w > λ/720; so 2,003H ≤ 0.167·λ/720 is enough, that is H ≤ λ/8,700,000. And R < N′/w ≤ λ/80.
* **Shares.** Edges inside clusters are in U and in no stretch: Σλ_i = N′−H. In §6 there put N′−H for N′. The piece of a stretch begins at the end of the cluster.
* **s and R:** cluster stages have a multiple of w edges, so nothing changes.
* **Side of z₂:** the end cluster with its lost leaves is a part of T with V nodes, joined to the rest by one edge; degrees 2V−1 in total, odd.
* **The permutation at the end, zones, passing on:** they see strands and stretches only. ∎

## 8. Every change against `PENDANT.md` §7, and notes

**Changes of the argument (Q)**
1. *The repair of sums is new* (§§1–3), in place of WEAVE_SHORT Lemmas 9, 10, 10′ and PENDANT Lemmas 9′, 10″. Two digits in three stand in blocks of 9 in which *every* split can be used; so one can go on from every state, for all digits, and this has a proof by hand. The order "a→z for all, then z→b for all, with spacers" replaces the overlapping small pairs. The numbers a_l need not be random.
2. *Ladders* (§5): edges are moved in small steps over ordinary places. So all sums to be repaired are near the middle, and the ranges [q, 3q+w/18), [5w/9, 13w/9) and Lemma 10's five top digits are not needed.
3. *Direct edges have exactly the new sums* 3q+1, …; so no missing sum lies near 3q.
4. *The ways of the special nodes* are kept apart by a fixed rule (τ in one group of cells for each stage) in place of random directions.
5. *Pieces:* by counting tops; T's need no attention.

**Same argument, words added:** the last end's row in Lemma 10 is shown to be new; o_i is defined by F−A−A′, so "last row in balance" and "X_M = 0" are told apart; the parts without branch node, the parity and the longest stretch as in the page's mend. *Not used, not judged:* the corollary on impossible windows, §§7.6–7.7 there.

**P⁺:** no argument changed; the referee's three clarifications are in the text (which strand goes where; end clusters; w²).

**Own lead (not a claim).** *Theorem 9 of `WEAVE_SHORT.md` without a computer.* Its Lemma 11 uses the exchange lemma only to repair sums in a base stage. §3 here would take that place, if the edges inside the clusters, whose sums are fixed, can be brought into range. That needs exchanges with top digits outside 3, 4, 5; Lemma 4 leaves room for it, but I have not worked it out.

## 9. Checked by program

Not needed for the proof. `sh notes/proofs/check_leafy_ends_B/run.sh`, about 17 minutes, or in parts `run.sh 1` to `6`; [output](check_leafy_ends_B/run.out). Own programs, no code of the page.
* [`small.py`](check_leafy_ends_B/small.py): the table; Lemmas 2 to 6 in every case (Lemma 4: 177,147; Lemma 5: 37,179; Lemma 6: 54), with the choices of this page.
* [`window.py`](check_leafy_ends_B/window.py): **Lemma 12 with numbers of 332 and 422 digits,** the exchanges of §3 included: **14 of 14 right,** 3 to 7 special nodes with up to 5 neighbours, 11 to 23 rows, 37,000 to 131,000 edges changed. Checked: in each stage all edges taken out are base edges with different marks; ends and sums change exactly as wanted; X_M = 0; from every special node, T and U the *whole* piece is followed through all rows and the fan: a tree, right degrees, at most one special node, right number of strands. *Controls:* with one exchange left out, and with one edge moved to another place with the same sum, it is refused. *I had expected* that without the turning cells (φ in place of τ) two special nodes would meet; 3 of 3 such runs were right. So τ is what the proof uses; these runs do not show that it is needed.
  *Not as on the page:* T and U between 0.1w and 0.45w, longer steps in the ladders, free choice at random among allowed splits in place of the rule in §3; so t can be about 100. Lost leaves are not put in.
* [`pplus.py`](check_leafy_ends_B/pplus.py): Lemmas C, D and the sizes of §7.
* *Not done:* a whole tree with Lemma 12 (w is too large to write out).
