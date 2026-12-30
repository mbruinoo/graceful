# Brief: reader B on the smaller bound, m ≥ 10⁷k²·ln(16k) (30 Dec 2026; the stronger model, ordered by the acting helm)

**Paused 30 Dec 08:19** on the acting helm's order: BOUND.md §§8–9 may replace the Fourier proof; reader B would read that instead. **Resumed 08:23 on §§8–9** (the author's sketch run held).

First version: [`BOUND.md`](../../src/gracious/BOUND.md). Referee A: [`bound_A.md`](../../tools/meet/referee/bound_A.md), stands (optional fix: cite the end of step B section 2 as reused). This is a real improvement (k from about the fourth root of m to about its square root), so it gets the deciding read.

Write **one self-contained clean proof**, `notes/proofs/bound_B_30dec.md`: the unchanged sections of [`step_B_30dec.md`](../proofs/step_B_30dec.md) written in, nothing by reference.
**Attack first:** the split of section M1 to M3 and the outside region; **second:** uniformity in k of every constant. Report the attack in its own section, written before the clean proof is final.
**Also in the same file:** the version for sums in any finite abelian group (step B section 9, which a referee passed: [`step_sec9.md`](../../tools/meet/referee/step_sec9.md)), if the smaller bound carries over; if it does not, say where it stops.
Words table, one picture, credit and prior work as in step B (BOUND.md names Barvinok and Hartigan as seen only in a search summary: check or say so). Machine first then by hand: say what is machine-only.

**It counts only if your own check passes:** your own programs in `notes/proofs/check_bound_B/` with `run.sh` under 10 minutes and controls that fail (do not read the author's or referee A's programs before writing). No status is yours to set. At most 4 threads, no single wait over 3 minutes. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions.
Report ONCE to the deputy session, under 100 words.
