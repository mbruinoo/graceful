# Surplus 3: where it stands (stopped 24 Dec 2026)

**Nothing is proved or claimed. The first scan is encouraging: with margin 6 instead of 5, every one of 12,000 random words had a usable cut for every node.** Stopped on the helm's word, because the line from [Statement A′](../../notes/proofs/aprime_24dec.md) to every inner node ([`INNER2.md`](INNER2.md)) may make surplus 3 unnecessary.

The question: [Theorem U₂](SURPLUS2.md) (Conjecture) with "up to three ahead" for "up to two ahead". Words as there; *margin m* = a wish keeps an end node off the first or last m places of its side.

## What was run

* **Cuts** ([`margincut.cpp`](margincut.cpp), [log](tables/surplus3_scan.txt)): 4,000 random words each at 45, 55, 65 letters. Worst miss 7, always with a free bare node in both pieces, which margin 6 allows. This was the expected result.
* **Small sizes** ([`unify.cpp`](unify.cpp), `out/unify 3 14 17 26 6 256`, [part log](tables/surplus3_base_part.txt)): pairs (word, node) with a wish still open, at a very low search limit. *Open means not found, not impossible.* Stopped during 26 nodes; the second run (limit 4096, to 33 nodes) never started.

| nodes | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|
| pairs | 22,100 | 33,285 | 51,744 | 78,108 | 120,456 | 182,050 |
| not settled | 14,199 | 12,749 | 11,610 | 9,637 | 7,380 | 4,991 |

## Next step, if it is taken up

1. `RUN3=1 out/unify 3 16 26 33 6 4096`: does the count reach 0, and where?
2. If so, the hand argument of SURPLUS2.md §2 with one more ahead and margin 6. Its cases at the edge (§2.3, §2.4) use "surplus 3 is impossible" and need a new reason.
3. Then the computed part as in SURPLUS2.md §3. Keep the mask correction of [`small2.sh`](small2.sh) at 65 nodes ([`MASK.md`](MASK.md)).
