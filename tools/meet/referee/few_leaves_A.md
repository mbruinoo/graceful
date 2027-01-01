# Referee A: Theorem R (`notes/proofs/few_leaves_B.md`), 1 Jan 2027

**Verdict: stands, with these words.** I found no step that breaks, and so no smallest counterexample. Part 2 rests on `weave_B` and `leafy_ends_B` as given. The page's programs and output were not run or opened.

## Words to add

1. **§5, "T and U": say that the T_i are random too.** The text makes only the U's random (all but one), but "Random ones" in condition 3 uses T_(i+1). A T_(i+1) is "one too many", so a ladder starts at it and takes out its upper edge, with mark 1−T. If T were a fixed number, this would be a further constant mark, outside the three classes. Choosing the T's like the U's (highest digits fixed, the rest random, the computed U absorbing them) cures it. `leafy_ends_B` §5 has the same wording. This touches every window; it is a missing word, not a failure.
2. **"Given" is a little wider than the brief says.** §6.3 uses Lemmas C and D of `leafy_ends_B` §7 (the P⁺ part, also marked Proved), not only §§1–6. Both are short. I checked the two tables of Lemma C by program and Lemma D by hand.
3. **§2 (B):** "branch node" means three or more neighbours in T″, exits counted. The case b = p needs this.

## The attacks, in the writer's order

* **Lemma 6, condition 3.** Taken-out edges with constant marks are those at nodes of F in the upper row (2), those at nodes of F in the lower row (0), and the (x̄, ȳ) (1). The ways now start only at U's and zone nodes, so no edge of a way has a constant mark. Apart from item 1 there is no other such pair. Within a class the top digits are 4, 4, so the rule is the same; across classes the marks differ in every cell.
  * Addition (i) of the fresh reader now carries weight. I re-read it: J_l and J_l′ are never neighbours, so their B's are free of each other; Lemma 6 takes the digit of A as given; J_l′ is cleaned by Lemma 5 whatever its carries. It holds.
  * b_l against b_l and against taken-out or way edges: every b_l holds an inner ladder place. Inner places are fresh, and enter the other marks with coefficient −1 or not at all. No identically zero difference found.
* **Lemma 2 and (2).** Re-derived: the places, the sum 2h·x + h(h−1)/2 + hν + τ, and the sums o, …, o+Σc+2u−1. With h ≥ 5, a sum or difference of two forms has at most four t's, so it is never 0 or a multiple of the relation mod 3. The case with three ones (neighbouring differences) needs h ≠ 3, which holds.
* **Lemma 4 and 5.3.** Re-derived by hand, including the zone shift in split points and sums. G ≤ 0 holds with no border (every e·g ≤ 0), and with a border after raising τ.
* **Lemma 1 (B).** Rows are at least 1 in both shapes. Row 1 is usable: its nodes have no cluster edge to row 0.
* **§6.3.** The excluded case of Lemma 1 is exactly "one end u₀ with e = −1, all other e = 0". A single small lost leaf as u₀, a one-node cluster, and a u₀ with many lost leaves are all covered. Each further cluster uses up one arc and gets two strands.
* **§1.** A big node that is an end, or inside a cluster, causes no trouble: lost leaves enter no length or count, so (1) and N″ ≤ (m−1)λ_H + 2mκ hold.

## Own programs (`tools/meet/referee/work_few_leaves/`)

* `rows.py 1 40000`: Lemmas 1 and 5 as written (including g = ±5·4^s in about half the cases, small g in the rest), w about 10^60, balance checked by direct row-by-row bookkeeping without Lemmas 3 and 4. **14,810 sets right** (25,190 draws fell in the excluded case). 7,078 of all draws kept had two or more big nodes in a row.
* `zone.py`: Lemma 2 with 2 to 4 big nodes in a row: **891 zones right.** The other draws found no admissible t's at the small widths used; no identity failed.
* `fill.py 1 5`: whole windows at w = 243 with zones, up to 5 big nodes in one row. **20 windows right:** every stage has its sums exactly, no cycle, at most one cluster in a piece, and out(D) strands each. One further instance stopped because T and U did not fit at this width.
  * *Not as on the page:* stages filled by search instead of ladders and Lemma 7; small g's; wider ranges for T, U and t. So this tests §§2–5 and the statement of Lemma 6, not the repair step, which I checked by reading only.
* `lemmaC.py`: the two tables.
* Not done: a whole tree built by the proof; a program for the exchanges of Q.

## Literature on Part 2 (short search, three queries)

No α-labelling result for any number of leaves at a bounded number of nodes of a large tree turned up. Seen in search summaries only, none read:
* Barrientos and Minion (2017): any numbers of leaves added to any nodes of the smaller side of an α-tree give an α-tree. It is near Part 2 and not cited on the page. It needs the base α-labelled and keeps to one side. Worth a look before writing up.
* A version of Gnang's arXiv:2202.03178 dated 27 Dec 2026 is reported to claim graceful labellings for all large trees. That is graceful, not α.
