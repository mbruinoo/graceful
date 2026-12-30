# Read: Sethuraman and Murugan 2016 (30 Dec 2026)

G. Sethuraman, V. Murugan, *Generating graceful trees from caterpillars by recursive attachment*, Electron. Notes Discrete Math. 53 (2016) 133–147,
[doi](https://doi.org/10.1016/j.endm.2016.05.012). Read in full (text layer; figures 1–4, 6, 7, 9, 10 looked at small). Supplied by the author.

**Result (Theorem 2.2, Remark 3.1).** Start with a caterpillar that is not a star. Merge a chosen spine node of a copy of a second caterpillar with *every* non-leaf. Repeat, with a new caterpillar each round.
Every tree so built has an α-labelling.

**Method, in our picture** ([`figures/snake_slide.png`](../figures/snake_slide.png)). Run through the copies like a snake: up the first, down the second, and so on. That order is the spine of one long caterpillar with the same leaves. Number the caterpillar the
usual way. Neighbouring copies are mirror images, so the edge from tip to tip has the same length as the edge between the two attaching nodes. Slide it there. No length changes. (§3.1: the edge may stop at any mirror pair on the way.)
They credit the edge exchange to Burzio and Ferrarese 1998.

**Checked** with our own program, [`src/lit/recursive_attachment.py`](../src/lit/recursive_attachment.py): 2,000 random trees, 1 to 3 rounds, up to 1,098 nodes, all α.

**What the method gives beyond their statement (Observation, 5,000 random trees, 0 failures; same program, second part).** After one round the copies need not be equal. Take a spine u₀ … u_t with any numbers of leaves; each two
neighbours u_{j−1}, u_j carry one equal arm each (any caterpillar arm X_j, its own for every j); u₀ and u_t may each carry one more arm, free. The same mirror argument applies: the edge u_{j−1}u_j sees only the two copies of X_j between its old and new place.
Nearest read: Barrientos 2025, Theorem 2.4 (matched sizes).

**Use for us.**
* *Lobster and long-arm pages:* no overlap with arms of unequal, free lengths; here arms come in matched neighbours.
* *Star cutting:* it is a rule for adding at every non-leaf at once. It never leaves the α world, so it says nothing on trees without an α-labelling.
* *Rulebook:* "matched neighbours cancel" is a rule that uses only a bounded description of the link; worth offering as a feature.

**Their open questions.** (1) Does every α-labelled tree arise as such an attachment? As worded it cannot hold for small trees (a star is α, and nothing they build is a star). (2) If T has an α-labelling and T^A is a caterpillar, does T with T^A at every non-leaf have one? Testable on small T.

**Small slips.** Theorem 2.2 writes T^{A_i} for T^{A_{i−1}}; on p. 145 the edge labels should range over 1..N, not 0..N.
