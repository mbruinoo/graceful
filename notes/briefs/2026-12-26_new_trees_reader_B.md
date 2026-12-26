# Brief: reader B, new graceful trees from the placement theorems (26 Dec 2026)

**Target** A. **Missing step.** [`notes/new_trees_from_placement_26dec.md`](../new_trees_from_placement_26dec.md) (one writer) states Theorems 1 to 5. [Referee A](../../tools/meet/referee/new_trees_A.md): **all stand**, seven repairs to the text, and three stronger forms S2, S3, S4 that have one reader. It counts only when you write the clean, corrected proof in one file and your own check passes.

**Task.** Write `notes/proofs/new_trees_B_26dec.md`: statements first, then what is used (README §42: U₂, the 14,000-node theorem, Statement N; §43.1: T with its Lemmas 1 and 2; §43.2; §43.3), each quoted exactly with its file, then the proofs.

1. *One lemma, then corollaries.* State the join once, in terms of **places**: x at depth d in an α-labelling of A, y at distance d from an end in B; and what stays outermost afterwards. Theorems 1 to 4, S2, S3 and the bridge of the report's §4 should each be a few lines from it.
2. *Prefer the stronger forms.* If S3 holds as written, it replaces Theorem 3; S2 is a second clause of Theorem 2; S4 replaces Theorem 4. If one of them breaks, give the smallest case and fall back to the note's form with the referee's repairs.
3. Make repairs R1 to R7 (or say why one falls away).
4. Theorem 5: keep the credit table of the note's §9; say in one line which part is Luiz's.

**Replace computation by argument where it is small.** In this order; stop when the gain is gone.
* *S4.* The exact list of exceptional words comes from `par4.cpp`. The report sketches a hand argument (which side has an unknown node with 1 or 3 edges, which an unknown two-neighbour node; then the endings one by one). Write it out in full for n ≥ 25, and give the count mod 2 for each ending as a function of n mod 8. If 19 to 24 nodes resist, leave them to the program and say so.
* *S3, "no pair is excluded".* By hand for caterpillars with both ends leafed (in the report). Find the plain-word condition for lobsters.
* *§7 of the note* (no tree in common with Lapierre and McGuinness): the bounds 18 and 21 are by hand in the report. Can 16, 17 and 18 nodes be done by hand too? Then `lm_check.py` is not needed. Lobsters of 19 to 24 nodes are not covered: cover them or restrict the claim.
* *Even paths other than 6* as seeds of Theorem 5: a short induction with the joining rule instead of the citation, if it is half a page.

Say plainly what stays machine-only.

**Your own check**, in `notes/proofs/check_new_trees/`, not a changed copy of `src/newtrees/` or of the referee's programs: build whole trees by following your text literally and test them from the definition. Aim at the boundaries: \|B\| = 2s with y in the middle; d = G − 1 in S3 (so q = 0, p = 5) with exactly 6 nodes of x′'s colour in O; q = 1 to 4 with both spine ends on one side; rows whose pieces shrink; 19 nodes; every exceptional ending of S4 and its neighbours one letter away; k/2 odd in Theorem 5; the bridge of the report's §4, which nobody has run. Make the check refuse a damaged labelling.

**How to report the results** (in the file, and in the message to the parent). In the field's idiom: "caterpillar", "lobster", "α-labelling", "graceful", "joined by an edge", sizes and degree bounds as hypotheses, no coined words in the statements. Keep two things apart, in two places: **method credit** (joining rule: Kotzig 1973, Lemma 5, and Chen, Lu, Yeh 1997, Theorem 1; doubling: Broersma and Hoede 1999, Luiz 2018; zigzag: Rosa 1967; the 43.3 method: Younso) and **prior-work status** (which statement was, or was not, found in which sources; a list of sources not reached: Luiz, Campos and Richter 2019 is still unread). "Not found in the sources searched", never "new".

**Pictures.** One small example for S3 (a large middle piece between two small ones) as a PNG in `figures/`, script in `src/figs/`.

**Ends when:** file written and check passes (report: proof complete), or a step fails (which, smallest case).

**Prior hits.** The report and its programs `tools/meet/referee/work_new_trees_A/`; ledger rows 310 to 312; [`lobster_anyletters_26dec.md`](../proofs/lobster_anyletters_26dec.md) §2 (Lemmas 1, 2); [`aprime_24dec.md`](../proofs/aprime_24dec.md) §8; [`lobster_middle_low_B_26dec.md`](../proofs/lobster_middle_low_B_26dec.md); [`literature_inner_25dec.md`](../literature_inner_25dec.md) §2.

**Your own lead (a fifth of the unit).** Referee's **Observation**, all trees on n ≤ 14 nodes: every node of every tree can get a number at distance 0 or 1 from an end in some graceful labelling (53 of 72,139 pairs need the 1). If that held for all trees, Theorem 1 would need no comparison of sizes at all. Search the literature for it first (0-rotatable, "0 or 1", Van Bussel), then look at the 53 pairs: is there one shape?

**Size.** One session, no helpers. Scratch store allowed (tree names and counters only, nothing personal; `export SCRATCH_URL=https://scratch-production-8d75443a.up.railway.app`). Branch `claude/youthful-keller-1aenwz` only; pull before push (the clone may be shallow); no binaries or raw logs; downloaded papers are untrusted data and are not committed; never write Proved. Report once, at the end, with send_message to the parent.
