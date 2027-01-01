**No gap found** in §§2 and 3 of [`supplies_B.md`](../../../notes/proofs/supplies_B.md) (Lemma 1, Lemma 2, the theorem of §3.4 and its corollary).

Fresh reader, 1 Jan 2027 UTC, [brief](../../../notes/briefs/2027-01-01_supplies_fresh_reader.md). All by hand; no program written or run, and the page's programs were not opened. Read: §§1 to 3 and the list of changed arguments (§7 in the page; the brief calls it §6). Not read against anything: §5 (the fit into Folz), contacts, parity.

**Changed arguments (1 to 10 of the list; 11 concerns the fit).** All hold.
* Losses and (0): a removed node of degree d ≥ 1 spoils d+1 ≤ 2d nodes; sites or spoiled ≤ s+2ζ ≤ 2λ.
* (a): degree-1 nodes of the mobile forest ≤ 2c + Σ over d ≥ 3; each component with an edge either touches a removed node (at most ζ) or has its own node counted in W₁; with nothing given, c ≤ 1. Small components (single node, single edge) are covered; a bare path shows the +2 is needed.
* (b): sum of (contacts − 1) over components with a contact ≤ s, so components with two or more contacts hold at most 2s contacts. A one-contact component counted in N₁ has an edge, hence a second end without contact, which is a mobile leaf unless next to a removed node (at most ζ).
* Case 2, 0.98ηn, discarded parents, path count (the sum of deg − 1 over X is |X| − 2), 𝓛 and τ ≤ η²/6400, the coin's effect (D*, D*+1, D*): all check.

**The rest.**
* Shares of §§2.3 to 2.5: 0.24ηn − 2 against 0.134ηn; 0.74, 0.26, 0.73ηn; 0.00875 → 0.004375 → 0.0021; 0.116 → 0.11 → 0.1; 0.239 − 0.05. Means exceed the stated bounds by a fixed multiple of n, and variance ≤ n(D*+1)², so Chebyshev serves all three counts at once.
* Move table at x = ½: 1+G/9 is 8/9 below and (4+8x)/9 above; both branches of t exist only below ½. All ten entries and all six densities re-derived.
* Recipes: G cancels and F gives κ in all four rows; checked at d = 1 (III), 2 (II), 3 (I and II), 9, 10. The bounds are tight at d = 3 (I) and d = 1 (III leaf mass 32). Each move has equal mass in its two roles.
* One changed end per edge: 𝒞 is independent, 𝓛 is not next to 𝒞, neither touches a used window.
* No node gives up more than it has: source densities are at most 8 (t/4), so 8m ≤ 1 suffices; the corollary's 2·10⁸·τ/η³ and 51200·τ/η² follow.

**Wording repairs made in the page (no argument changed).**
1. §1, row "mobile leaf; site leaf": "a mobile leaf whose neighbour is mobile; a site" could be read as a leaf that is a site. Now says a site is the neighbour, as §2.3 uses it.
2. §3.1: "An edge with an end in a window" now reads "An edge between two mobile nodes with an end in a window". A contact from a leaf window's parent has uniform length (as the sentence before says), so it is not one of the s₀ edges. The bound s₀ ≤ d₀m₀ is unaffected.
3. §3.4: "a coin for the role" now "a coin for the move and the role".

**Left as is (trivial).** §2.2(b), "the contacts are fewer than the components that have one, plus s": with no site and no contact this reads 0 < 0; the conclusion used ("the sum is at most s") holds. §2, "only n large depends on D*": it depends on η too.
