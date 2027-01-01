# Brief: referee for the hole lemma and its limit

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 3. Model: Sonnet (short arguments, by hand). Two notes lean on these, so they should stand.

**Text:** [`large_rules.md`](../large_rules.md) §1 (Lemma H, Lemma H2, "How large P must be") and [`two_holes.md`](../two_holes.md) §1 (two holes need p ≥ t₁t₂ − max(t₁, t₂)).

**Attack:** the joint w and the number c; both directions e = 1, −1; does H2 need more about w₂'s hole lying inside T′'s numbers after stretching; "p ≥ (k − 1)t" and the case k = 1, p ≤ t, which rests on [Theorem C](../proofs/fixed_rules_B.md) (does C's hypothesis hold there, with w in the role of v and any number on w?); in the limit: lowest terms, both cases, t₁ = t₂, holes at one node, what shapes of hole it does *not* exclude. Own program from the statements: all P to 8 edges.

**Prior work, half an hour:** the hits are in two_holes (Koh, Rogers, Tan 1980 Theorem 5; holey α-labelling, Eshghi 2003). Is Lemma H itself a special case of a printed theorem?

**Report** `tools/meet/referee/holes_A.md`: a line per statement, then the rest. Then, if no gap: write the clean page `notes/proofs/holes.md` yourself is **not** your job; reader B does that.
