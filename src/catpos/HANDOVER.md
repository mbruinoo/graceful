# Handover, caterpillar unit (24 Dec 2026)

**Settled:** [`WRITEUP.md`](WRITEUP.md) and [`THEOREM.md`](THEOREM.md) (class S), both Proved; [`TAIL.md`](TAIL.md) (bare tails, not refereed).
**Waiting for two readers:** [`WIDE.md`](WIDE.md), Theorem U (class U, surplus 1). Base 31 to 64 nodes finished, 0 open.
**Nothing is running.** `cover.cpp` was stopped at 34 nodes; reader B's own search replaces it.

**Files that are not in the repo:** `out/bad1.txt` (pairs not settled at 16 to 34 nodes; needed by `cuts`, `mid`, `small`; rebuild with `BAD=out/bad1.txt out/unify 1 …`, see the head of `unify.cpp`) and the certificates `out/w*.cert` (488 MB; rebuild with `./wide_base.sh 35 64`, about 6 hours on 4 cores).

**Next:** (1) hand proof of Lemma 2, along reader B's case analysis for class S; (2) a base program that shares nothing with `unify` / `mid`; (3) surplus 2 with margin 6: same argument, only the base is missing (more words: growth 1.43 per node against 1.37); (4) three bare nodes in a row.
