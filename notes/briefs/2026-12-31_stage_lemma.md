# Brief: the stage lemma (31 Dec 2026)
**Model:** the stronger one, the same writer (the one strong thread; a proof with no known route). **Target:** Target A of [`SCALES.md`](../../src/blurred/SCALES.md): degrees at most Δ, no bare path of more than C nodes, n large: graceful. **Missing step:** Lemma S (one stage, exactly, errors not growing), then Lemma K (the corner).
**Prior work:** as listed in SCALES §5 and in the last four briefs; [almost every tree](../proofs/almost_all_B_31dec.md) §4 for the placing of the inner nodes, [the finish](../proofs/switches_B_31dec.md) Lemma 2 for a law computed from the actual state.
**Order of work.**
1. *The linear question first, by hand.* The state after a stage is a small error function; the next law is computed from it. Write down the map from error to error. Which errors can the leaves absorb, which modes survive (you name one: sum of slots + sum of numbers = sum of places), and is each surviving mode steered back or only carried along? If one grows by a factor above 1 for each stage and cannot be steered, that ends the attempt: say so.
2. Then exactness: the leftover places and numbers pushed outwards (§5 point 3). Count, for one stage and over all stages, that the kept leaves and early numbers suffice and that what is pushed outwards is itself a small error for later stages.
3. Then the random placing for one stage, quoting what carries over and proving what does not (tree edges to nodes placed at much smaller scales; open edges with ends fixed in advance).
4. Lemma K only when S stands; a table is allowed if it must be, for finitely many (σ, λ) or by monotonicity.
**Coming beside you:** a referee on Lemma 2 and Proposition 1; the report is `tools/meet/referee/scales_A.md`.
**Ends:** Lemma S proved (unrefereed), or the exact mode or count that fails. File: `src/blurred/STAGE.md`. **Pace:** by hand, few and short runs.
