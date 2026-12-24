# Handover, caterpillar unit (24 Dec 2026, 17 h UTC)

**Settled:** [`WRITEUP.md`](WRITEUP.md), [`THEOREM.md`](THEOREM.md) (class S) and Theorem U ([`WIDE.md`](WIDE.md), clean proof [`wide_24dec.md`](../../notes/proofs/wide_24dec.md)): all Proved. [`TAIL.md`](TAIL.md) (bare tails): not refereed.
**In work:** [`SURPLUS2.md`](SURPLUS2.md), Theorem U₂. Argument written; computed part done except 50 to 65 nodes.
**Running:** `./wide2_tail.sh 51 65` (size 50 before it, from `out/go.sh`; logs `out/tail_fill.txt`, `out/tail_listed.txt`, `out/tail_mid.txt`, open pairs settled by reader B's search in `out/tail_long.txt`; needs `out/b2/base`, built by `small2.sh`). If it is gone, start again at the first size missing in `out/tail_mid.txt`. At the end: copy the logs into `tables/wide2_tail43.txt`, fill the row in SURPLUS2.md §3, tell the helm.
**Not in the repo:** `out/badU2.txt`, rebuild line in SURPLUS2.md §3.
**Missing before Proved:** two readers, and a second set of programs for 31 to 97 nodes.
**Leads:** surplus 3 with margin 6 (one random word of 45 letters wanted 7: see [`HALF.md`](HALF.md)); the exact sum passes through a cut additively (reader B, [B] §9); three marked nodes in a row.
