# Briefs: checks on ⌈3n/4⌉ different lengths (31 Dec 2026)
**Object (unrefereed, computer-assisted):** [`FIVE_SEVENTHS.md`](../../src/blurred/FIVE_SEVENTHS.md): every tree on n ≥ 4 nodes has a numbering with at least ⌈3n/4⌉ different edge lengths.
**Models:** referee A Sonnet first; then a Sonnet reader B who answers A (computer-assisted: two separate programs).
**Prior-work hits:** [`lit_nearly_31dec.md`](../lit_nearly_31dec.md) (Rosa–Širáň 1995, 5n/7; Barrientos–Krop, 3/4 for lobsters only); `LITERATURE.md`, section "The line" and the Rosa–Širáň row; the verified transcription of Rosa–Širáň (ask the deputy).
**Referee A:** attack the gluing lemma, the decomposition of an arbitrary tree into pieces, the routing round the 7-node end tree, rounding at small n, and whether the finite list is complete; own program from the text, with controls. Output `tools/meet/referee/sevenths_A.md`.
**Reader B:** after A. Clean proof in one file `notes/proofs/sevenths_B_31dec.md` with its own program in `notes/proofs/check_sevenths_B/` (`run.sh` under 10 minutes, controls that fail), written before reading the writer's programs. Say which steps are machine-only.
