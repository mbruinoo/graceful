# Referee A: SMALL_POWER.md, every tree, error n^ε (31 Dec 2026)

**Verdict: stands, with small repairs. No fatal gap found.** DEPTH_LOG.md was taken as true. **First gap:** section 4, point 4: the choice lemma is given plain lane *counts*, but section 5 needs lane counts *weighted by c* (repair 1). I wrote none of the material. No status is set here.

## Attacks, in the brief's order

1. **Lemma 1 and identity (1): hold.** By hand: a mark cuts off more than m/k nodes, so fewer than k marks; with Q and the root at most k+1; closing under "lowest node above both" gives at most 2k+1. Every part has one edge up and at most one down. Two edges of a part starting at one node, ending at one node of S, or a part of one node, change nothing; a connected set smaller than k is taken whole. All edges leaving a part go to the set just above, not higher. Depth at most 1/β.
   By program (from the text): every tree on 2 to 13 nodes, every k from 2 to n+1, 4 random choices of root and labels; 400 random trees to 3000 nodes; 500,110 parts with random Q. All pass. Control: without the closure step, 154 of 200 random trees break the two-edge claim.
2. **"Set" for "node" (DEPTH_LOG sections 2 to 5).**
   * Holds with sets: Lemma 1 there (V whole, at most a polynomial in n, length a power of log n; rare big sets go to another family by leverage); (2) (every set has one parent set, so |G| ≥ lane size); (3) (τ_F = 2M_F n′/|F| with |F| sets, so n′ cancels); τ_F ≤ n′/Λ; (6) with amounts Σs; (7)(a) as a rate of sets; (7)(b) (sets of one height are disjoint subtrees, so |F|μ_F ≤ n′); shares (a group has at least M_F/2 sets); Z and U (sets times 3k).
   * **Counted as 1, and needing words:** lane counts (repair 1) and height 0 (repair 2).
3. **Section 5: holds after repair 1.** The difference Σ_F A_F(e+c−s) splits as written; z = s−1−e − Σ(c−1 over family child sets) is linear in V. In the sum over child sets, Σ_{b<j} 2x_b = P₊ + P₋ at t_j up to E units, not adding up over b. Between moments, and in the last stretch, each side moves by one stretch: at most about M_F sets times 3k. Z with two edges to the top: at most |Z|; children of U: at most |U|. Up to 3k numbers per set and a whole group at one moment are within δ. Real slot near planned slot plus "planned slots below x number x ± δ" gives x ± 2δ, then the claim.
4. **k enters once.** M, E, ρ, L, Λ, N₀ count sets. δ = Λ^{4D+7}·K·k appears where sets become nodes or edges. In (7)(b) the node mass μ_F cancels. No product over layers.
5. **Colours: hold.** Low nodes before y are Π(colour 0) from + plus Π(colour 1) from −, which is half of Π(s). Star: leaf sets split half and half between orientations; my program gives error 0.
6. **Unnamed cases.** Star: above. Path: item 7. All nodes in U, or n small: the error is at most n, absorbed in K(ε) or in the bound on |U|. k near n: one or two sets.
7. **Program:** below.

## Repairs (all small)

1. **Weighted lanes.** Planned slots below x are compared lane by lane, and a child set gives c_w = 1 or 2 slots. Family-wide sums of V control c over all lanes together, and lane counts control the number of sets, not of edges. Read literally, one lane may draft its c = 2 sets early and another its c = 1 sets early: both conditions hold, and the lanes' stretches end at different times. Say: **the rows of each lane carry weight c_w** (separately for the two relative orientations), or split every family by c (the writer's program does split, the text does not). The choice lemma allows either: weights are at most 2.
2. **Height 0.** In DEPTH_LOG these nodes are all alike (V = (1)) and "up to ρ" suffices. Here height-0 sets differ in size, colours and edges. Say: their drafts are chosen by the choice lemma with the sums of u and uuᵀ, like every other family.
3. **Wording.** Section 4, point 5, "(n′·|F_ℓ|/|F_q| in (3) ...)" is garbled: (3) is |F_ℓ|/|F_q| ≤ Λ^{2D}. Section 6 should say that the program's cut is not exactly Lemma 1 (bound 2(k+2), sets up to 2k+4 nodes left whole, a different closing rule).
4. **Not checked:** the rate remark (that "n large" is uniform when D grows with n); DEPTH_LOG's referee did not check it either.

## Own program

[`work_small_power/`](work_small_power/): `lemma.py` (cutting and identity), `control.py`, `plan.py KIND SIZE K M` (sections 3 and 4: families by height and c, V with every route, nested moments, clock, shares by θ = b + uᵀΓ⁻¹w clipped to [0,1], c-weighted greedy rounding per lane). It replaces the choice lemma by greedy balancing and does not test Lemma 1 of DEPTH_LOG. Every run asserts each number used once, identity (1) and the part sizes; errors are counted from the edges.

| tree | n | k | M | error | shares ½ | every second layer turned over |
|---|---|---|---|---|---|---|
| one path | 40,000 | 8 | 10 | 367 | 366 | 26,820 |
| one path | 300,000 | 8 | 10 | **419** (writer: 406) | 407 | 231,914 |
| one path | 300,000 | 64 | 10 | 1,497 | 1,496 | 280,545 |
| uneven: paths at one node, 40 or 400 long, 0–1 or 0–9 leaves | 112,853 | 32 | 40 | 1,738 | 1,777 | 45,401 |
| the same | 369,090 | 32 | 40 | 3,034 | 3,043 | 186,430 |
| the same | 953,592 | 32 | 40 | 3,559 | 3,574 | 495,645 |

* The turned-over control bites. **The shares ½ control does not:** at these sizes the error is about group size times set size, so these runs say nothing about the need for balance.
* With groups smaller than the length of V (M = 10, length 81) up to 40% of shares are clipped and one run gives 3,619 against 757 with shares ½: groups too small, as the proof allows. In the three uneven rows of the table (M = 40) at most 1% are clipped.
