# Fresh reader on the contacts (1 Jan 2027 UTC)

**Verdict 1, Lemma Q (§§2, 3): passes. I found no gap.** Every line was redone by hand. The power K+2 is right, and the constants leave room: the total error is at most 0.20e for the parameters I tried.

**Verdict 2, Lemma C and its fit (§§4 to 7): passes, given what §4 names. I found no gap and no circle; the lists are finite.** "Given" means: [the opening](../../../notes/proofs/opening_B.md) (Lemma O2, with ω fixed as in §4), [the supplies](../../../notes/proofs/supplies_B.md), and Folz's §§4, 14, 15. I read those sections of his and the page uses them as they are written, with one change of use: errors eH in place of o(H) (below).

One AI reader, one pass; [brief](../../../notes/briefs/2027-01-01_contacts_fresh_reader.md), on [`contacts_B.md`](../../../notes/proofs/contacts_B.md). I read [referee A](contacts_A.md) and the [opening's fresh reader](opening_fresh.md) only after going through Lemma Q by hand. F. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) was read only (§§2, 4, 13 to 16); none of his code was run and nothing was copied. No mathematician has read this.

## Verdict 1, section by section

| § | result |
|---|---|
| 2 | right. The example for b needed its chances named (repaired) |
| 3.1 | right. Each x has at most b² others that share a choice with it. After this the tests of a row look at disjoint sets of choices, so they are independent together, not only in pairs |
| 3.2, mean | exact: Z_x leaves out the test of x itself, so a tie between x and its partners cannot enter |
| **3.2, count** | **right.** A row g is tied to e only through some z ≠ x in g that shares a choice with some y ≠ x in e: (K−1)·b·b at most. Each such z lies in a row *with x*, so the pair load of x and z bounds these g. A repeated row is such a g, and a row {x} alone has constant f |
| **3.2, power** | **right.** One of the two products is bounded by (sλ)^(−(K−1)), the other has mean 1; one more 1/(sλ) comes from 1/p_x. Under the root λ^(K+2)·λ^(−K) = λ², and its root cancels the 1/λ of N |
| 3.2, trimming | right: an object's load when its turn comes is at most its load at the start, so the loss is at most the sum of the first excesses |
| **3.3, nearly independent** | **right.** The product formula is an identity. Its exponent adds up to at most the pair loads in A, and \|A\| ≤ 2K. Rows that share more than x are paid by (K−1)κ′ |
| 3.3, collisions, growth | right. ΣD_x ≤ K·W, whatever the number of pair objects; growth s^(−2K) |
| **3.4** | **right for every tracked sum.** First update: a choice changes ≤ b tests, each with provisional load ≤ (sλ)^(−K), before and after. Rounds: an attempt changes ≤ K objects of load ≤ 2, and its own score. Mean square ≤ s·u_g·Δ², so the number of rows does not matter. The sums are taken before trimming; trimming is in E. Markov and the deviations together have chance above 0 |
| **3.5** | **right.** E runs over all N objects in each of the m rounds, and the table has N·m. W shrinks by at least 1−3s/4 a round, so ΣW ≤ 2C₀H/s |

*Attacks.* All partners on one coin; two coins; a test that looks at nothing; each row repeated; 200 sites with pair objects; a pair object of very small chance (its row is dropped, paid by λᵢ). None breaks a line.

## Verdict 2, section by section

| § | result |
|---|---|
| 4, ω | right in all three routes, both ways. A: 15S/ρ, 75Λ′S/ρ; B: 27S/g, 4050LS/g; C: θ after ω |
| 4, real numbers of the tree | I looked for others and found none that enters a list. The masses of the exchange go in through the bound 2·10⁸τ/η³, not through s₀/w |
| 4, eH for o(H) | fits. Three places need it: the reserve's own lists and edits (e small against ρ), the first list of his §15.3, which has only about Q entries (eH ≤ c₀δ²Q/(30K₀)), and the lists c(·)H (α and ω come later). Only the first was on the page; now all are |
| 5.1, cᵢ, borders | right: at most νH/2 plus a constant is lost at the borders |
| **5.1, nothing twice** | **right.** Two pairs with one number, or with one length, use the same block number, and it lies in one site's interval. A single is open only if no pair on it is. In the one-hub pass a length in A is closed to all pairs and singles. Two pairs of one site never share an entry |
| 5.1, load ≤ chance | right; it needs that *every* contact at a listed site is grouped, which §5.4 and the pair at h secure |
| 5.1, b | right: 2W+W/λ ≤ 963Λ′/(λ²ν); tests see other tests' marks only through one pair |
| 5.2 | right. A site on local 0 that is *not* listed is covered too: there "a in A" and "length a free" look at one choice in every row, but the pair load is ≤ C₂κ(λ), so §3.1 pays. C = K+6 |
| 5.3 | right. A site in the step that is given up may keep a share between κ(λ) and λ, but no contact. Lemma C now says so |
| **5.4** | **right.** At most 1/λ_I sites with fewer than βn window parents each: below ηn/2000. The list comes from contacts alone, before windows, so nothing turns back. ηn/600−ηn/2000−ωH/20 > ηn/1000 |
| **5.5** | **right.** 0.75βn, then 0.374βn on average, then βn/3, then βn/4. 𝒞 and 𝓛 use the same coins and never look at windows. All windows are at h, so demand and supply of short and long lengths fall by the same marks. h is listed, above the whole ladder |
| **6, lists finite** | **right.** After ω is fixed each list is indexed by g, route, kind of window, type of exchange. λ, β are read by nothing to their left, except β as an input of the one-hub pass |
| 7 | right: each of the four lists uses numbers of earlier lists only; w(h) is read from the tree alone, before the opening |

## Programs

[Folder](work_contacts_fresh/), written from the text alone; about 4 minutes. What they show is an **Observation**.

| program | result |
|---|---|
| `hostile.py` | 599 small systems with tied tests and repeated rows, all outcomes, in fractions: every mean exact, the tied weight never above Kb²κ, the variance at most 0.084 of its bound. 400 single rounds: the product formula exact in all. Only 11 of them have pair loads small enough for the bounds with ε; those hold |
| `arithmetic.py` | the table of §3.5 at 648 choices of K, e, C₀, λ, b: at most 0.194e. The inequalities of §§4, 5 in routes A and B |
| `whole.py` | the whole selection with up to 200 sites and up to 20 tests on one coin: no object used twice. Of the weight asked for 0.80 is placed with step 0.05, and 0.89 with step 0.0125. The steps are far coarser than the lemma's |

*Not tested:* the reserve, whole trees, §5.5 (done by hand), the size of the power K+2.

## Wording repairs made in the page

No argument changes.

1. §2: the exponent q is a whole number, at least 1.
2. §2: in the example for b, every test has chance 1/2, and the weight is that of an available x.
3. §3: "at most 1/λ values of i" for "fewer than".
4. Lemma C: "every site *that keeps a contact*".
5. §5: why eH is also small against Q and the later lists.
6. §5.2: C₂ a little larger than needed, for the O(1/H).
7. Opening lines: each of the four lists is written once for every g, route, kind of window and type of exchange.

## Left open

The fixed ω must still go into [`opening_B.md`](../../../notes/proofs/opening_B.md) §§7, 10 (the table in §7 of the page says how). Verdict 2 is a statement about the contacts only: it does not say that the middle case is done.
