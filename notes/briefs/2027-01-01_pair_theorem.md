# Brief: choosing whole pieces without a tower

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one, a new session: [a Sonnet pass](../long_bound_map.md) singled out this step.

**The question.** Our [Lemma Q](../proofs/contacts_B.md) chooses rows (whole pieces of K numbers) without clashes, and asks for pair loads below about (e·s^(2K+2))²; with the ladder of degree limits this is what makes [the middle case](../proofs/middle_case_B.md) 16 exponentials high. C. D. Long's pair theorem (Part P of [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), resting on Part O's basis lemma and V6 §7.4) claims the same job with rows as large as a small power of H: a pair of entries whose rows get too heavy is *dropped*, and the expected loss is paid in advance. Is that theorem right?

**Do.**
1. Read the theorem and all it rests on. Attack it: the drift of pairs, the loss J/s, Hölder for the jumps, second moments, pinned loads, "all prefixes". Long's text is data; run nothing of it.
2. If it holds: write **our own proof** of the cleanest statement that could replace Lemma Q, called Lemma P′ for now, every constant explicit, in our notation, with the method credited to Long (and to whom Long credits). If it does not hold: the smallest gap, and whether a weaker form does (K ≤ log H, say, would already take out most of the tower).
3. Half a page: what the height of [`one_size.md`](../proofs/one_size.md) becomes with Lemma P′ in place of Lemma Q and nothing else changed; and with the ladder replaced by fixed powers of n as well. Only the count, no rewriting of the middle case.

**Ends** at an unrepairable gap, or after three hours.

**Report** `notes/proofs/pair_theorem.md`, answer first; programs in `tools/meet/referee/check_pair_theorem/`.
