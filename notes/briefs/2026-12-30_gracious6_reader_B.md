# Brief: reader B on "every tree is 6-gracious" (30 Dec 2026; Opus, ordered by the acting helm)

Referee A: [`gracious6_A.md`](../../tools/meet/referee/gracious6_A.md), **stands with a small repair**. This is the deciding read of a new statement about all trees (published proof: k up to 5, Grannell, Griggs and Holroyd 2001), hence the stronger model.

Write **one clean file**, `notes/proofs/gracious6_B_30dec.md`: the statement and definitions; the put-back step **by hand** (including the repair when the relabelled node or its parent touches another cut); the induction and base; the argument that
every tree with at least 6 edges has a listed piece, at every size (repair from A: half (B) is `centroid.py` **and** `small.py 6 M`, M at least 10, together; fix the stale sentence about `survivor.txt`); the two programs; and exactly which computations remain
**machine-only**. Method credit: theirs, with the list found by program. A Words table and one picture: a real tree, a piece cut and put back, with its linear diagram.

**It counts only if your own check passes.** Write your own checker for the certificate and your own test for half (B) (do not read referee A's code or the authors' checkers before writing), in `notes/proofs/check_gracious6_B/` with `run.sh`, with controls that must fail
(A found several of the existing controls empty: make yours bite). Do not edit anyone else's files except that you may say what `src/gracious/WRITEUP.md` should change. No status is yours to set. At most 4 threads, no single wait over 3 minutes.
Report ONCE to the deputy, under 120 words: passed or not, commands, running times, what is machine-only. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody.
