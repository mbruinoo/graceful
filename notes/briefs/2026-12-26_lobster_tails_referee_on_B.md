# Brief: referee on reader B's clean proof, lobster tails (26 Dec 2026)

**Target** (`notes/target.md`): A; lobsters.

**Missing step.** `notes/proofs/lobster_tails_26dec.md` (reader B) is complete by its own check. It contains material that referee A never saw: (i) the pasting lemma for two labellings with equal states, with a fixed window width K added to the state; (ii) "allowed stays allowed" as a lemma, including the case where the top forcing is lost; (iii) that the two sides differ by at most 3. House practice: new material in a clean proof is attacked before the status Proved is entered.

**Task.** Attack (i) to (iii) and the logical skeleton (do the three parts cover every n from 19 and every allowed pair, with the exact meaning of "excluded" used consistently). Read the argument line by line; build small adversarial cases by your own program (labellings whose states agree in everything but one component: does the pasting then fail, and does the lemma's hypothesis catch it; the largest K actually needed against the K fixed). Do not re-run the big tables: three programs already agree on them. Do NOT review section 7 (the corollary); that is a separate result.

**Ends when:** verdict on each of (i), (ii), (iii) and the skeleton: stands / stands with a repair (give the line) / fails (smallest case). Write `tools/meet/referee/lobster_tails_onB.md`.

**Prior hits.** `tools/meet/referee/lobster_tails_A.md` (referee A, section 1: full state and repeat proof), `src/lobster/TAILS.md`, Kotzig 1973 Lemma 5 for the cut. Nothing in the literature on this statement (searches 25, 26 Dec).

**Size.** Short unit, one session, no helpers expected; a fifth for your own lead. Branch `claude/youthful-keller-1aenwz` only, pull before push. Report to the parent with send_message.
