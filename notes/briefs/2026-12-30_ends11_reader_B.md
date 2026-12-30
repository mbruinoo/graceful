# Brief: reader B on ENDS11, spine ends on chosen places for d, g, i, j (30 Dec 2026)

Referee A did not pass the first version ([`ends11_A.md`](../../tools/meet/referee/ends11_A.md): a gap in the walk's pruning rule), repaired it and closed all 65 pairs. The writer
has entered the repair in [`ENDS11.md`](../../src/cubic3/ENDS11.md). Write the clean, corrected proof in one file, `notes/proofs/ends11_B_30dec.md`. **It counts only if your own check
passes.**

**The check.** (1) Run [`check.sh`](../../tools/meet/referee/ends11_A/check.sh) end to end, but as independent parts side by side (about 3 hours in one go is too long for one
container); say exactly how you split it. (2) Produce your own certificate for the pair (0,9) and compare it with
[`cert64.txt`](../../tools/meet/referee/ends11_A/cert64.txt) (thread order varies, so compare what must agree). (3) There is **no second, independently written walk**: write your own
if you can do it within the unit, at least for pi = 0; if not, say so plainly, since computer-assisted results keep two separate programs and without it no status should follow. (4) Rerun
steps 2 and 3 (`sh src/cubic3/ends11/run.sh`). (5) Test whole labellings from the definition with your own checker, with controls that must fail. (6) Argue the pruning rule yourself:
that whatever finishes the earlier sequence finishes the later one, including the ban loop.

**Machine first, then by hand:** where a computation is small, try to replace it with a written argument; say which remain machine-only. A Words table and one picture with a real
labelled tree and its linear diagram (figures/ends11.png may be reused if credited). State the result in the field's idiom.

**Model: Sonnet** (a known route). About a fifth is your own lead. No single wait over 3 minutes; at most 4 threads. Report ONCE to the deputy, under 120 words, with verdict
(passed / not passed and why), the commands and running times. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; change no one else's files.
