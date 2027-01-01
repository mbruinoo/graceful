# Brief: few leaves, stretches of any lengths, by hand; then with leaves hung on

1 Jan 2027 UTC, acting helm. Model: the stronger one, the session of the reader B of Theorem Q (its own lead; it holds the new exchange lemma).

**Target served.** Trees with few leaves are the other end of the list; and with pendant leaves they are the busy-node trees that no theorem covers.

**Part 1 (bounded attempt).** Theorem 9 of [`WEAVE_SHORT.md`](../../src/blurred/WEAVE_SHORT.md): *for every ℓ there is n_ℓ such that every tree with at most ℓ leaves and at least n_ℓ nodes has an α-labelling* (Kotzig 1973, Remark 13). Two Sonnet referees passed it; it rests on the computer-checked Lemma 10. Can the exchange of [`leafy_ends_B.md`](../proofs/leafy_ends_B.md) §§1–3 (**Proved**) take its place, so that the whole proof is by hand? Sums of the fixed edges inside clusters must be brought into range (top digits outside 3, 4, 5; Lemma 4 has room). Write the clean proof, `notes/proofs/few_leaves_B.md`: you then act as its reader B for the parts taken over from WEAVE_SHORT, and a fresh reader follows for what is new.

**Part 2.** Put it together with Theorem Q. *Wanted:* for every m there is n_m such that: if T′ (T without some of its leaves) has at most m special nodes and at least n_m edges, T has an α-labelling, whatever the lengths of the stretches and the numbers of lost leaves. *Obstacle to look at first:* leafy nodes close together must each stand at the split point of a row; the balance law (`leafy_ends_B` §4) then speaks about the cluster as a whole; `PENDANT.md` §7.2 has small impossible windows. Clusters of caterpillar are done (Theorem P⁺). If some clusters cannot be placed, name the smallest and say what is true without them.

**Prior work, to be credited in the text:** Kotzig 1973 (statement); **Zhang, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026, claims Part 1 with the bound N − 1 ≥ (2ℓ−3)[2^16(2ℓ−1)]^50000; that proof has not been checked by us.** So Part 1 is a second, independent proof at most, and is not called a first. Part 2: nothing found in our notes; Liu [arXiv:2612.24069](https://arxiv.org/abs/2612.24069) is nearest (many leaves against few inner nodes). Do not read Zhang's proof for ideas.

**Ends the attempt:** Part 1, if a fixed sum cannot be brought into range by hand in reasonable length: say where, and go to Part 2 with the lemma as it is. Runs of a minute, in parallel. One picture of a real small tree for Part 2. Status *unrefereed*.
