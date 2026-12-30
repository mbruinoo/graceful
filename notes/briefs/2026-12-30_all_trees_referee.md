# Brief: referee A, then reader B, on "all but finitely many trees are A-cordial" (30 Dec 2026)

**Read:** `src/alltrees/ALLTREES.md` (one page), and only the statement of `notes/proofs/short_B_30dec.md` (its theorem for A-cordial and k-gracious, every c).
**Serves the target:** it removes the last condition on the trees, and settles Conjecture 6.3 of Erickson and others 2022. If it stands it is a headline result, so attack it hard.

**Referee A (Sonnet, 60 minutes).** Attack: (1) does (S) really hold for every c, also c ≥ k, in the statement and in the proof of short_B? Read every place in short_B where c is used. (2) The count of inner nodes in section 3 (nodes that become leaves later; a node chosen twice; stars; the last tree).
(3) The lemma for differences, small k, even k. (4) The constants. (5) The definition of A-cordial against the paper (arXiv 2211.10044, Definitions 2.2 and 6.2, HTML version readable). Own program: section 3 as an algorithm on large random trees built by hanging bunches in many rounds, with C and K made small by hand, watching the inner-node bound; controls.
**Reader B (Sonnet, after A).** Clean file `notes/proofs/alltrees_B_30dec.md`, attack first.
**Literature (inside A's hour, 15 minutes):** "weakly A-cordial", papers citing Erickson and others, 2023 to 2026.
