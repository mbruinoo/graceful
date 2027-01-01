# Brief: referee A for long stretches with a number

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: the stronger one, a new session.

**Attack** [`long_stretches_number.md`](../proofs/long_stretches_number.md): Theorem L, N ≥ 10^5610·m. Press §3.4 (the demands of Lemma Q with these numbers), §5.4, §6.4, §6.7, and §7 (the joining, exact lengths of all stretches). Then:

1. *Small truth:* run the finite pieces of §4 yourself, from the text alone.
2. *Extreme trees:* one path of A·m edges and all other stretches of length 1; a star whose legs are all long but one; all stretches equal; a tree with m = 1, 2, 3; a hub with m legs. Does every step have what it asks for?
3. *Cited lemmas* ([Lemma Q](../proofs/contacts_B.md), the packets and the rotation in [reserve_B](../proofs/reserve_B.md)): are they used exactly as stated there?
4. *Folz's text* ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§3 to 8, read only, nothing run or copied): is a condition there that is missing here? Judge the "harmless slip" in §7.1 that the writer reports; say exactly what it is and whether it touches that theorem (the Lean proof passed our check).

**Report** `tools/meet/referee/long_stretches_A.md`: verdict first; what to repair; a line per section.
