# Brief: Lean for the last step of the cordial theorem (30 Dec 2026)

**Model:** Sonnet. Four hours. **Serves:** the largest claim has been read by AI models only; a formal check of the statement and of one step is independent of all of them.
**Prior-work hits:** none formal in LITERATURE.md or `public_work_survey_26dec.md`; the GitHub issue 43918 (Z_8) is unverified and is not used. Mathlib has Erdős–Ginzburg–Ziv for ZMod n.

1. Define A-cordial for a finite simple graph and a finite abelian group, exactly as Definition 2.2 of Erickson and others (arXiv 2211.10044). State the theorem: for every finite abelian A, the trees on `Fin n` that are not A-cordial have bounded n.
2. Prove it **from (S) as an explicit hypothesis** ((S): README 46, sums, every c): sections 1 to 3 of `notes/proofs/alltrees_B_30dec.md`. The numbers may be weaker than in the file.
3. If time is left: the block step for cyclic groups (Hall 1952), or the abelian Erdős–Ginzburg–Ziv.
No `sorry`, no `native_decide`, no new axioms in what is reported as done; print the axioms. The hypothesis (S) is named in the first line of every report, so that nobody reads this as a formal proof of the whole. Output: `lean/Cordial/`, a paragraph in `lean/STATEMENTS.md`.
