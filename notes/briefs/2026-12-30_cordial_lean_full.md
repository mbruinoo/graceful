# Brief: (S) itself in Lean, so that the whole theorem is formal (30 Dec 2026)

**Model:** the writer of `lean/Cordial/` (Sonnet; the first pass went very well). Up to six hours. **Serves:** a complete formal proof of "for every finite abelian A all but finitely many trees are A-cordial" replaces every AI reading of it.
**Prior-work hits:** as in [the first Lean brief](2026-12-30_cordial_lean.md). Nothing formal known.

**Only `SHyp A K C` for SOME K and C is needed** (any size, however bad, may depend on A in any way). So do not formalise the paper's numbers. First spend up to an hour finding the proof of (S) that is easiest for Lean, on paper:
* the refereed one, `notes/proofs/short_B_30dec.md` (probability can be replaced by counting or by an averaging argument over a finite type);
* a deterministic one: for bad constants, a greedy or pigeonhole choice may do in place of chance (many pieces of the same kind, cancelled in groups of |A| by Erdős–Ginzburg–Ziv, which you have; exactly balanced copies as in `notes/proofs/constant_B_30dec.md`);
* using the shorter section 3: only trees whose nodes all carry fewer than about 4k leaves may matter (removing at least 2k leaves already pays for the one lost inner node), which would turn (S) into a statement with c bounded by a function of k. Check this first, it may make the hypothesis much weaker.
Write the chosen argument in `lean/Cordial/PLAN.md` (one page), then formalise. No `sorry`, no `native_decide`, axioms printed. A partial result is reported with its remaining hypotheses in the first line.
**Ends the attempt:** a lemma that needs more than a day; name it and stop.
