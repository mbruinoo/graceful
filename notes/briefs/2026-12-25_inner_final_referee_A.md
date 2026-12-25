# Brief: referee A on the parts reader B wrote new in `notes/proofs/inner_25dec.md`

**Target served.** Option A: the inner-node theorem (Conjecture H for n ≥ 14,000). **State.** Row 272: reader B's
proof is complete and its check passes; the helm holds the word Proved until the parts that are B's own, and so
have had no attack, have had one. **Missing step:** that attack, on the final text (not on INNER4).

**Attack these, in the final file.** (1) The Stacking Lemma and the derivation of all eleven layouts from it.
(2) Parity: P1, P2 with its exception, the last paragraph; the order "free cut z before c" in L2, W, R2; the
corrected parity facts for 1^k and 0 0 1^k. (3) Lemma 3 by hand for t ≥ 49, and the join with the programs at
t ≤ 48; U allowed to t = 13. (4) The short-side count (n ≥ 13,866 for t < 900) and how the ranges of the size
part cover every (t, n) with n ≥ 14,000: no gap between ranges, between t < 900 and t ≥ 900, or at leaves.
(5) B's verifier: read it; does it check what the text claims, in exact arithmetic, with conditions derived
independently of the search that found the certificates? (6) The three small gaps and nine unclear places the cold
reader found were repaired but not reread: reread them. (7) The list of computed facts: does each really have two
programs that share no code? Verdict: holds / holds with these repairs / false line (which).

**Ends the attempt if:** a false line with no local repair, or a (t, n) with n ≥ 14,000 not covered.
**Size.** Half a usage window, at most 2 subagents; at the limit stop and report. Output: a section appended to
`tools/meet/referee/inner4_A.md`.
