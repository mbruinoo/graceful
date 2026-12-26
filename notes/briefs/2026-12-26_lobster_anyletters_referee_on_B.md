# Brief: referee on reader B's proof of Statement T (26 Dec 2026)

**Target** A. **Missing step:** reader B's clean proof `notes/proofs/lobster_anyletters_26dec.md` (ledger row 298) passes its own check, but it contains material no one else has read: (1) the parity step for 47 nodes and more, now a hand proof with one lemma on inserting 4 letters; (2) the rule that a cut with d = 5 may only be used for q at most 11; (3) the claim that places up to 5 are never the top of the rest (a side with a spine end has at least 7 nodes); (4) the five repairs of referee A as written in its section 7. The helm's practice: new material by reader B is attacked before Proved is entered.

**Task.** Attack exactly those four items, and the join between hand argument and computation (does every case of the statement fall under a named computation or a written argument; are the hypotheses of the cut rule, Kotzig 1973 Lemma 5, met where it is used). Try to break the 4-letter lemma on small cases by a short program of your own. Run `notes/proofs/check_lobster_anyletters/run.sh` once and read `check.cpp` for whether it tests what the proof says it tests. Do not redo the base or the block tables (three programs agree: rows 291, 293, 298).

**Ends when** you can say: stands / stands with repairs (list the lines) / gap (smallest case). Write `tools/meet/referee/anyletters_onB.md`, leading with the verdict.

**Prior hits.** `tools/meet/referee/anyletters_A.md`; `tools/meet/referee/lobster_tails_onB.md` (same job on the tail theorem, house format); `notes/proofs/aprime26_25dec.md` (parity rule).

**Size.** Small: one session, no helpers, about an hour. A fifth for your own lead. Branch `claude/youthful-keller-1aenwz` only; pull before push; never write Proved. Report to the parent with send_message.
