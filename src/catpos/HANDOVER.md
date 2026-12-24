# Handover, caterpillar unit (24 Dec 2026)

**Settled:** [`WRITEUP.md`](WRITEUP.md) and [`THEOREM.md`](THEOREM.md) (class S), both Proved; [`TAIL.md`](TAIL.md) (bare tails, not refereed).
**Waiting for two readers:** [`WIDE.md`](WIDE.md), Theorem U (class U, surplus 1). Base 31 to 64 nodes finished, 0 open.
**Nothing is running.** `cover.cpp` was stopped at 34 nodes; reader B's own search replaces it.

**Files that are not in the repo:** `out/bad1.txt` (pairs not settled at 16 to 34 nodes; needed by `cuts`, `mid`, `small`; rebuild with `BAD=out/bad1.txt out/unify 1 …`, see the head of `unify.cpp`) and the certificates `out/w*.cert` (488 MB; rebuild with `./wide_base.sh 35 64`, about 6 hours on 4 cores).

**Lead:** [`HALF.md`](HALF.md): a short cut lemma for every surplus bound with margin β + 16 (needs a base); the half margin tried there does not close under the induction.
**Next:** (1) a reader for the hand proof of Lemma 2, [`LEMMA2.md`](LEMMA2.md) (n at least 104; [`handcut.cpp`](handcut.cpp) tests it); (2) a base program that shares nothing with `unify` / `mid` (referee A is asked for one); (3) surplus 2 with margin 6: same argument, only the base is missing (growth 1.43 per node against 1.37), the case list of LEMMA2.md has to be redone; (4) three bare nodes in a row.
