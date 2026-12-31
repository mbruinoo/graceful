# Brief: "every tree" in Lean, stage 2 (31 Dec 2026)
**Model:** the same session and model as stage 1 (Sonnet; it did stage 1 in one go). The stronger one only for a lemma that has resisted two honest attempts; ask first. **Serves:** the outside reader's first question. **Prior work:** [stage 1 and the plan](../../lean/SmallPower/PLAN.md); nothing of this kind was found in Mathlib in stage 1.
**Aim:** `SmallPowerStatement` proved, from `exists_arrangement`, `choice`, `regular`, `count_sorted`.
**Order, with a stop after each block to commit and report one line:**
1. *Statement of the inside first:* write Theorem 3 (arrangement in, numbering out) and derive `SmallPowerStatement` from it and stage 1, with Theorem 3 as the only open hypothesis. So the whole outside is closed before the plan is begun.
2. *The risky part next, not last:* the clock. Definitions for blocks k to m of the plan (moments, groups, shares, clock) as finite lists of (interval, amount), and the two statements everything hangs on: (6) with (8), and (9). Then the induction (a), (b), (c) of section 6 in one theorem. If the list form is clumsy, a clean alternative: an increasing piecewise linear map from drafts to times, one per level.
3. The rest: f, g, h, i, j, then e, n, o.
**Constants:** any constants that work. Do not follow the page's numbers where larger powers make a step easier: a worse exponent e_D is fine as long as the statement "for every ε, error at most K(ε)·n^ε" follows. If the explicit form costs much, prove the ε form and say so; then `Statement.lean` gets that form as its main theorem.
**Rules:** one Lean process at a time; no `sorry` in what is called done; three standard axioms; `#print axioms` at the end; no outside code. A step the page does not justify is reported at once: that is worth more than progress.
**Ends:** the theorem; or after twelve hours what stands and an honest estimate of the rest.
