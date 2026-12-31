# Brief: the exact theorem with two leafy nodes in Lean, stage 1 (31 Dec 2026)
**Model:** the session that did `lean/SmallPower` (Sonnet): 13,000 lines in two hours, no failure. **Serves:** the only exact result of the line; its proof is probabilistic, where slips hide best. **Prior work of ours:** [`lean/SmallPower`](../../lean/SmallPower/PLAN.md) (cutting, trees with parent maps), [`GTCStatement.lean`](../../lean/GTCStatement.lean) (graceful). In Mathlib: look first for McDiarmid, Azuma, bounded differences, martingales, Hall's theorem.
**Page:** [`two_stars_B_31dec.md`](../proofs/two_stars_B_31dec.md).
**First a plan** `lean/TwoStars/PLAN.md`: the theorem in Lean (graceful as in `GTCStatement`); the interface between chance and exactness: "a placement of the rest with (star) and all tests near their ideal values"; every lemma with its Lean form and size. Can the random argument be done by counting over a finite product, with an exponential-moment potential in place of martingales? Then no measure theory is needed.
**Stage 1:** (a) section 1 complete: the finish, Lemma 1 and Lemma 2, purely exact; (b) section 7 from the tests: "if the tests are near, the finish goes through"; (c) section 2, the strip counts.
**Not now:** sections 3 to 6; stage 2 after the plan has been read.
**Rules:** as before: one Lean process at a time; no `sorry` in what is called done; standard axioms only; no outside code. A step the page does not justify is reported at once.
**Ends:** the plan with (a) to (c), or eight hours.
