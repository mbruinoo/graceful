# Brief: reader B on the smaller size bound (30 Dec 2026; Sonnet)

On the acting helm's order. **First version:** [`SMALLER.md`](../../src/alltrees/SMALLER.md), Theorem 1 (many inner nodes is enough; so all trees from order about k² ln k). **Referee A:** [`smaller_A.md`](../../tools/meet/referee/smaller_A.md), stands with small wording repairs; main one: "0 on every node" does not zero v′, though w₀ still solves (C2). Its program passed 216 of 220, the four misses boundary trees that pass at larger size.

**Prior-work hits:** `LITERATURE.md` lines on Erickson and others (Conjecture 6.3), Hovey 1991, Driscoll, Cichacz–Krupińska–Woźniak 2025, Müyesser–Pokrovskiy §6, Hall 1952, Erdős–Ginzburg–Ziv; `notes/lit_constant_30dec.md`; `public_work_survey_26dec.md`: no hit for cordial. Referee A's one search saw no earlier bound (snippets only).

**Write** `notes/proofs/smaller_B_30dec.md`, **attack first**, **self-contained**, so that it replaces `short_B` plus `alltrees_B` as the one proof of the headline (all but finitely many trees are A-cordial, every finite abelian A; and the k-gracious version), with repairs in. State the size explicitly. Ignore the "small cores" section (not proved). Words table, one picture.
**It counts only if your own check passes:** programs in `notes/proofs/check_smaller_B/` with `run.sh` under 10 minutes and controls that fail; do not read the writer's or referee's programs before writing yours. Say which computations are machine-only. Set no status. No outside code.
Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions; at most 4 threads, no wait over 3 minutes. Report ONCE to the deputy session, under 100 words.
