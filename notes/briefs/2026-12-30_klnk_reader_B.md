# Brief: reader B on the k ln k step (30 Dec 2026; Sonnet)

On the acting helm's standing order (reader B after a pass). **First version:** [`KLNK.md`](../../src/alltrees/KLNK.md). **Referee A:** [`klnk_A.md`](../../tools/meet/referee/klnk_A.md): stands, small repairs, no proof gap. Repairs: "O(k ln k)" holds for cyclic or bounded-rank groups only (all groups: k ln² k); cite Hovey's order-k sufficient check; the gain starts at k = 6; `check_klnk.py` is not "exactly as in the lemma". It does **not** claim all trees from that order.

**Prior-work hits:** `notes/public_work_survey_26dec.md` lines 130, 137, 245–246 (nothing cordial found); `LITERATURE.md` lines 257–273 (Müyesser–Pokrovskiy, Erickson and others, Driscoll–Krop–Nguyen, Driscoll, Gallian DS6); Alon–Roichman for the expander.

**Write** `notes/proofs/klnk_B_30dec.md`, **attack first**, with the repairs in, saying exactly what is and is not claimed and which parts rest on `smaller_B_30dec.md` (Proved). Words table, one picture.
**It counts only if your own check passes:** programs in `notes/proofs/check_klnk_B/` with `run.sh` under 10 minutes and controls that fail; do not read the writer's or referee's programs before writing yours. Say which computations are machine-only. Set no status. No outside code.
Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions; at most 4 threads, no wait over 3 minutes. Report ONCE to the deputy session, under 100 words.
