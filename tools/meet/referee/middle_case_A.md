# Referee A on the joined page (1 Jan 2027 UTC)

**Verdict: passes, with small repairs. No join fails.** Each of J1 to J16 holds against the statement on the cited page (or its proof, where the page says so). Fact 1, (2) to (6), the formulas for α and θ, the order of the finish, parity and the count of 16 are right. **One printed bound is wrong as it stands:** the row "Lemma R, M large" of §8. It is not enough by itself. N(η) is still right, because another row of the same table is larger.

One AI reader, one pass; [brief](../../../notes/briefs/2027-01-01_middle_case_referee.md), on [`middle_case.md`](../../../notes/proofs/middle_case.md). The parts were taken as their own readers left them, the reserve in its [new form](../../../notes/proofs/reserve_B.md). Folz's paper was not opened for this pass: I did not compare the page with his text. No mathematician has read it. Until a reader B writes it, this is a written argument passed by one referee with repairs.

## To repair

| | where | what is wrong | repair |
|---|---|---|---|
| **M1** | §8, row 6, M ≥ 10⁴⁰/θ_R | Lemma R needs 1300(T₃+3) ≤ θ_R²⁴K/12 with K = ⌊M/(3·10⁷)⌋. The "+3" alone asks M ≥ 10¹²/θ_R²⁴, and "at least half the mean" for the counts of its step 5 asks H^(1/3) above about 10¹⁰/θ_R²⁴. With θ_R ≤ 10⁻²⁵γ the row is short by thousands of orders of magnitude | put M ≥ (10¹²/θ_R²⁴)³. Row 8 already exceeds this, through p₁⁻²⁴ and c(g)⁻⁶, so N(η) and the height do not move |
| M2 | status; J8, J13; §§2, 4.3, 9 | cites `reserve.md`, "passed by one referee" | Lemmas R and P are Proved; cite `reserve_B.md`. The remark J13 wants gone is gone there |
| M3 | J10 and §5, the exception in Lemma P | worded for two *objects* (a number and a length) | it concerns two **entries of one node** (its number, the length of its own contact). The same two objects can also meet through other nodes; that part has the bound of Lemma P. The use is right: C₂ = 3/τ pays the exception with (3+1/τ)x, and the rest is added |
| M4 | §4.3, L4 | does not say that a node of reference has at most one contact (B5 of the reserve's reader) | **it holds here.** Add: a mobile node has at most one site as neighbour (O2, item 5), and a path window has no contact (Lemma 1, item 1), so the pair of ends of an open path window has none |
| M5 | §5, list 3, "k ≤ 3, k = d and k ≤ g" | s may have a degree k with g < k < d | "k ≤ max(g, d)". c(k) falls with k, so c(d)H serves |
| M6 | (6), second claim, "at most 10ω by the proof of (4)" | that is the case of a *new* number at the node before; a first number adds 4ω | 14ω. It is multiplied by ξ ≤ 1/200; the 20ωH has ample room |
| M7 | (3), last bound, "density at most 2" | true for edges between mobile nodes. A contact's new number can have density up to 4 (1−t/2) | a contact is not folded: at most (1+4/8)/H. The bound 3/H stands |
| M8 | §4.3 after §4.2 | the bounds "2/H, 3/H" are used after the window weights were changed | add: single laws are kept or fall. Inside a complete window the factor is at most 3/2 and the length had chance at most 2/H, so 3/H again |
| M9 | §3, step 6 | a used window could lie in the piece of s | one clause: windows are chosen outside it; the laws are computed with this piece present, then it is dropped (as for pieces given up) |

None changes a constant of §2.

## Section by section

**J1 to J16.** All compared with the cited statements.

* *J3:* more than λH neighbours and H ≥ n/2 give at most 4/λ such nodes, so 20·(4/λ)·Λ′.
* *J4:* by the proof of item 5; 0.9 and 1/2 are the right factors for the three routes.
* *J12:* the stronger error is now also printed below Lemma Q.
* *J13:* number and length x may both be marked. Such a neighbour occurs: in a spider with legs of 2 nodes the saved node is next to the hub on 0.
* *J14:* Q ≤ 6qS in each route; C gives at most about 5qS.

**Fact 1.** Right in each route. A: spares go to h−u. B: spares to vᵢ+p−v_j or h−vᵢ, the q's to at most 3; fillers have no edge but sit in the filled end. C: separate payments go to right h−u. Always h < S. Local numbers only shift by X ≤ S.

**§3, (1).** Mobile ≤ H needs that the S filled numbers sit on sites or removed nodes. They do. Regular edges ≤ H−1 in the same way.

**§4.1.** (2) right: l+1 and l−3 are the right measures, and the exchange enters only through the total. The step to (3) needs that number differences and shifts are independent, and that e_v−e_u and e_v−e₀ are symmetric: both hold. Contacts: |−j| is reached only for j ≤ R. Sites on a: the interval moves by a and each number weighs at most 2/H.

*Two nodes of one piece after the exchange:* at most one end of an edge was changed, the own shifts are untouched, and Lemma P uses only these.

**§4.2.** Right. Removing w and adding the open window gives back each anchor's law *for each fixed e₀*, which the outside edges need. One hub: the contact of an open parent is counted once, with its anchor; demand and chance for that length fall by the same P(a ∈ A).

**§4.3.** Right: at most two treated neighbours; at least H/4 legal numbers; 4δ+36ω; 40δ and 80δ. (1−200δ)(1+83δ−p) ≤ 1−p needs only p ≤ 0.58.

**(6).** First claim right. I get 214δr+73ωH and constants. The point is that with both first numbers in 0..M a length M−j has *both* ends among the r outer numbers, also at a site on a. Second claim right with M6.

**§5.** Right: what is left out adds up to less than the 3ωH between 77 and 80. The lists: each asks for marks that item 2 allows together; the means are at least twice the stated sizes; the lengths in list 2 lie in [0.33M, 0.55M].

**§6.** Each step uses only what is there.

| step | spends | does a later step miss it? |
|---|---|---|
| 1 | offers; outer numbers in P | counted again in step 4, by T(j) |
| 2, 3 | middle numbers in P, short lengths in D | paths in step 4: by the average over the open pairs, 8E₁(0.2j+2)/µ |
| 4 | outer numbers in A, P; 2 lengths in D for each path window | steps 5, 6: the 90δH in 740δH |
| 5, 6 | middle numbers, short lengths | Lemma R: 2500δH |

Spares, balls and fed components never see a selected piece as placed neighbour before their turn. The saved node is unplaced until step 6, and then sees all its neighbours. 820δj, 603δj+1200δj, 740δH, 5000δH, 1700dδH and the three set changes are right.

**§2, constants.** Nothing is read off the tree except which run applies. **α and θ against the opening:** every wish of its §§3 to 9 that I could find was compared, in routes A, B, C, with β, θ\* and d; θ no longer by hand only. All hold. L and Λ meet theirs with equality, the rest with a wide margin. The four lists are in a free order.

**§7.** Both congruences right, also with the shift by X (two ends for each open window) and with s last.

**§8.**

| row | result |
|---|---|
| 1, 3, 4, 5, 7 | enough. Row 7 also covers the last line of the table of Lemma Q |
| **2, Lemma O2** (the writer's reading) | **enough:** S against ρ and g, the even t in route C, its "+1", C against δj and ωH, K₀ against δ²H |
| **6, Lemma R** (the writer's reading) | **not enough alone: M1** |
| 8 | enough. H^(2/3) below ωH is needed too; row 1 does not give it, this row does |

*The count.* Right line by line: 5, 9, 12, 16. In list 1 g has height 2 and then g^(K_path) costs nothing, as K_path is a power of 1/η. In the later lists K_path has the height of g, so it costs one. β, θ\* and c(d) pass on 5, 7, 8 and 12.

**Small trees.** The page says nothing false about them that I could find; they are far below N(η).

* *h with t neighbours that have c leaves each, t and c even:* h is the only node of even degree. In all 6 labellings with 7 nodes its number is even. In the page this is the even case with one hub, and h is on 0. For t = 4, 6 there are labellings with h on 0.
* *c = 1, t = 6, 8:* many nodes of degree 2, so a saved node next to the hub. Labellings with h on 0 exist.
* *The 7-node example of the opening, with more leaves at h:* h is in E, route B, start 2, even.

## Programs

[Folder](work_middle_case_A/), about 3 minutes in all; they need `numpy` and `mpmath`. What they show is an **Observation**.

| program | result |
|---|---|
| `wishes.py` | 243 runs of §2 with its own constants (only the opening's K capped at 1000, which makes the test harder), 10206 comparisons in exact combinations of logarithms: all hold but row 6 alone, which fails in all 243 |
| `laws_types.py` | (2) from the moves for types I and II, which the page's program leaves out: at most 0.500 over (allowed 0.5), 0.500 under (allowed 1.5) |
| `changes.py` | §4.3 by simulation, 6 million pieces of 3 nodes, with the used numbers packed at the ends: changes 0.7δ (allowed 5δ), growth 2.2δ and 3.4δ (40δ, 80δ), loss of long lengths at most 0.10 of the bound |
| `fact1.py` | Fact 1 and (1) on 8 real trees of 249001 to 556114 nodes, all routes, openings built by reader B's program (small constants) |
| `relatives.py` | the small trees above |

*Not tested:* the selection and the finish on one tree, rows 4, 5 and 7 of §8 by machine. *Not judged:* the parts themselves, Folz's text, whether the theorem is new.
