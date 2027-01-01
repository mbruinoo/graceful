# Fresh reader on the joined page (1 Jan 2027 UTC)

**Verdict: holds. I found no gap in [`middle_case_B.md`](../../../notes/proofs/middle_case_B.md), no wrong constant, and no step of Folz's §§13 to 16 without a counterpart on our pages.** The theorem follows by a complete written argument from the lemmas it cites (O2, 1, 2 with the exchange, Q, R, P). Four wording repairs were made in the page; none changes an argument.

One AI reader who had read none of it; [brief](../../../notes/briefs/2027-01-01_middle_case_fresh_reader.md). Every step was derived by hand in the page's order. [Referee A](middle_case_A.md) was opened only after the verdict was formed. No mathematician has read the page. The status word is the helm's.

**How far this reading reaches.** All of the page, and each cited *statement* compared on its own page. Of the cited *proofs* I went through those the page leans on by their proof: O2 items 3 and 5, all of route C, and the count of windows at one hub ([contacts_B](../../../notes/proofs/contacts_B.md) §5.5). The other proofs of O2, Lemmas 1, 2, Q, R and P I read but did not referee again.

## The five points of the brief

**1. What is new in this version: all right.**

* **M1.** With K = M/(3·10⁷), 1300·3 ≤ θ_R²⁴K/12 asks M ≥ 1.4·10¹²/θ_R²⁴; T₃ is at most 3.2·10⁻¹⁰⁶θ_R²⁴M and does not matter. The smallest mean (rotation) is 6.7·10⁻⁹θ_R²⁴ of its range, the error allowed by the row is 10⁻¹²θ_R²⁴. The basic steps have 1.5·10⁻¹¹⁴θ_R⁵, which is larger since θ_R¹⁹ ≤ 10⁻⁴⁷⁵. So the cube is enough.
* **C = 5.** Route B on the left: 1 (site on local 0) + 1 (left 2 or 3) + 1 (the xᵢ: 4c with c < r/L+1/4, because p ≥ X) + 2 (jump numbers; in fact 4ε would do). Route A: 1+1. Route C: 2 on the right, 1 on the left.
* **B2.** κ(λ) = c₁λ^(K+6), and with b = 1000b₀Λ′/(λ²ν) one gets cλ^(K+2)/b² = C₂κ(λ) exactly. The exception costs (2+1/τ+1)x ≤ (3+1/τ)κ, which is at most (3/τ)κ with κ/τ to spare; row 5 puts Lemma P below 0.12κ. Right for every x ≤ κ.
* **Addition 1.** A needs ρ_A ≥ 166.7 and 833.3Λ′, B needs g ≥ 300L and 45000L²; with n/H ≤ 20/19 the margins are 877 against 1000 and 47369 against 50000.
* **Addition 2.** Fact 1 holds in each route: a placed node outside the filled ends always pays a place h < S and sits on h−u, h−vᵢ, xᵢ ≤ h or left ≤ 3.

**2. (6) and step 4 for paths, from nothing: I get the same.**

* (6): 5δr+R; 8δr+8C; 72ωH; 201δr. Together 214δr+73ωH+41. The step that matters is right: if both first numbers are in 0..M, a length M−j has both ends within j of the two ends, and at a site on a the mobile end is M−j+a. Causes at one node: 5ω+ω+2(4ω+10ω) = 34ω besides F; the page allows 36ω.
* A leaf can be made new for two reasons. An edge is still charged at most twice 5δ: when an open parent changes, the edge is charged to the leaf only, when a complete one changes, to one end only. So 80δ stands.
* Paths: each used outer number is x or y of one entry, each used short length spoils two entries (one by |a−x|, one by |b−y|), 2+600+1200 in all, and 1803δj+10 < p₁⁴j/40. For one ℓ of steps 2, 3 and one x only a = x±ℓ, b = y±ℓ are hit, at most 4 pairs, as a number is an end of one pair. The average needs α ≤ p₁⁵/(4800gV), which c(g) in α gives many times over.

**3. Lemma C: holds as it stands.** The ladder; 2K₀H/I ≤ ωH/20; listed sites at most 80Λ′/λ; what crosses a border weighs at most νH/2 and a rest paid by row 4; 1+η/100+40δ over 1−4ξ below 1+η/4; (1+η/4)(1−0.9η) < 1. Chance = load for pairs, and for single entries both fall by the same sum, because all pairs at one number, or at one length, look at one block number. Load bounds scale with λᵢ, as they hold node by node. Both kinds of window are never at a listed site, except at h, where anchor and contact are one object.

**4. Route C, α and θ, and row 2, by hand: all hold.** Put α = δ³s′c(g)min(β, θ\*)/(10⁹g²VK₁), s′ = ηg^(−2ℓ), θ = ηδω/(10⁶Λ′g^(ℓ+7)).

| wish (route C, opening §6) | needs | has |
|---|---|---|
| starts lost to long stretches | ≤ ηn/(8g) | D₂ ≥ 16g^(K+1)/η: equal |
| starts near the top, or near touching nodes | 4s′g^(ℓ+1), 4s′g^(ℓ+4) small against η/g | 4ηg^(1−ℓ), 4ηg^(4−ℓ), ℓ ≥ 80 |
| starts near sites | 8θg^(ℓ+5) | 8ηδω/(10⁶Λ′g²) |
| *these together* | ≤ ηn/(4g) | (1/8+4/100)·ηn/g |
| t paths apart, each excluding 4ℓg^(ℓ+10) | α ≤ 1.1η/(16g^(ℓ+11)) | α ≤ 10⁻⁹ηg^(−2ℓ−2) |
| sites ≤ ωH; numbers ≤ δωH | θ ≤ ωH/(2n); θ ≤ δωH/(10Λ′n) | both, by 10⁴ and more |

| other wishes on α | needs |
|---|---|
| route A | α ≤ η/(1280g^(1/3)); θ ≤ α/(8ρ_A) |
| route B | 1000α ≤ s′, ηg^(−13); θ ≤ α/(4g) |
| balls and fed components ≤ δ²H; losses ≤ ηn/200, βn/8; room for s, θ\*n/6 | 2(g+1)VK₁α ≤ 3δ³/(10⁹g) and the factors s′, β, θ\* |
| lists in steps 2, 3 | (V+1+2g²V+4g)α ≤ 8c(g)/10⁹ |
| one feeder | 4/g, 1/K₁+θ, 4α against β/2: g₀ contains 1/β³ |

*Row 2.* Here 1/ω ≥ 200/(δ²qα) covers what has 1/α or 1/Q in it: S ≥ 0.9αn, δQ/100 ≥ 2, an even t with S ≥ αn/2, the "+1" in counts of feeders. g^(2ℓ+20)/η covers the n-free part 4g^(ℓ+1) ≤ ηn/(100g). 1/(θω) covers K₀ ≤ 4/θ against δ²H and θ\*n. 8C+1 ≤ 4ωH is row 1. So the row is enough.

**5. Folz, §§13 to 16** (opened in the public repository, read only, nothing run or copied). Read through once, step by step, beside §10 of the page. **I found no step that is used and not proved here.** Places where I looked longest:

| his place | here |
|---|---|
| 13.1, passing to limits for hubs and supplies | not used; Lemma 1 |
| 13.4, windows only at hubs of small share | Lemma C, windows many hubs |
| 14.4, outside edges meet a retained node with an independent other end; marginals kept for each fixed e₀ | §4.2 |
| 14.5, no piling up of changes along a piece | §4.3, the bound for a new number "whatever all first numbers are" |
| 15.1, finitely many outcomes for each choice | not needed: Lemma Q allows any laws |
| 15.2, last sentence: uses of one entry are the same object or exclude each other | true here and implied by §5, but it was **not said**; one sentence added in §6 |
| 15.3, for paths \|a−x\| = \|b−y\| for one x only | list 2 |
| 16, number equal to length at a neighbour on 0 | list 3; Lemma R, item 2 |

## Section by section

| § | result |
|---|---|
| 2 | The list reads from left to right. No constant depends on the kind of window or the type of exchange, which are known only after the opening; so E, which needs θ, can be chosen before them |
| 3 | right. Mobile ≤ H since the S filled numbers and the S paid edges belong to nodes that are not mobile. s exists |
| 4.1 | (2): measures l+1 and l−3. (3): right, also in the order "drop negative contacts at 0, then move the sites" |
| 4.2 | right. More than (R+1)/4 values; factor within 0.08 of 1; total, each placed node's law and the loads come out exactly |
| 4.3 | right; (1−200δ)(1+83δ−p) ≤ 1−p needs p ≤ 0.58. L1 to L4 as stated in Lemma P |
| 5 | point 3 above |
| 6 | right. Losses outside (6) are below 0.3ωH. Each list asks for compatible marks; means are twice the stated sizes |
| 7 | right: (a) to (c); 6δQ; 820δj; 701δH for 740δH; 4643δH for 5000δH; (1480d+203)δH for 1700dδH; changes at most 1100δH in P, 2230δH in D, for 2500δH |
| 8 | both congruences right, with the shift by X, and with s last |
| 9 | every row is enough, by hand. Row 8 is also what puts H^(2/3) below ωH. Heights right: 5, 9, 12, 16 |

## Wording repaired in the page

1. §1: "the six in bold" counted the exchange or not; now "those in bold", and it says that two numbers are read off the proof of O2.
2. (6), second claim: why 4ω holds *given a*: the node before is independent of a given e₀ and has no exchange.
3. §5, one hub: says that the count at h stands in full in contacts_B §5.5. That page's own Lemma C has no status word, so the helm may want that table of six lines copied here.
4. §6: no number or length is used twice through two different objects.

*Left alone:* §9 says that route C and row 2 rest on referee A's program. They are now also done by hand, above.

## Program

[`laws.py`](work_middle_case_fresh/laws.py) (under a second, needs `numpy`); what it shows is an **Observation**. Pieces of two nodes with a contact, all outcomes at M = 300 and 401, before and after the changes: (3), (4) and the loss of the long lengths stay within their tallies (each loss with its own count, since δ and ω of the page are out of reach at this size). Opening of a leaf window at M = 200: total, parent's law, and falls of number and length loads equal the marks' chances up to 10⁻¹⁵.

*Not tested:* the exchange, the selection, or the finish by machine. No graceful labelling was made.

**Against referee A:** we agree everywhere. His M1 to M9 are all in the page. New here: the sentence on two objects, and route C and row 2 by hand.
