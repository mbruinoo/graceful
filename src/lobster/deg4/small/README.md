# A table small enough to commit for README §43.6 (brief `2026-12-28_alpha4_small_table.md`)

**Found: [`rows.txt.xz`](rows.txt.xz), 14,096 rows (122 KB packed, instead of 1,943,698), does the table's whole job** in the proof of
[`lobster_deg4_one_file_B.md`](../../../../notes/proofs/lobster_deg4_one_file_B.md). Every row is one of the rows of the big table. The proof is unchanged.

```sh
sh src/lobster/deg4/small/check.sh      # about 1 minute on 4 cores, 30 MB of memory; reader B's unchanged row check and walk
```

| | small table | big table |
|---|---|---|
| rows (B, T) | 13,238 + 858 = 14,096 | 1,943,698 |
| rows wrong (`check.py`) | 0 | 0 |
| Machine Lemma A: states, refused | 170,000 to 171,000 (varies a little with the threads), 0 | 4,862,922, 0 |
| time, memory of that walk | 1 s, 30 MB | about 4 minutes, up to 14 GB |
| Machine Lemma B (i): words to 27 nodes left over | the same 269 words (40 to 60 s) | 269 |

Since the 269 words are the same, `seven.txt`, `exceptions_B.txt` and the checks (ii) to (iv) apply as they are.

**Second program** (**Observation**: one run by this session, not part of `check.sh`): [`auto/indep.cpp`](../auto/indep.cpp), unchanged, also accepts the
table: 1,195,344 states, 0 refused; [`auto/trees.py`](../auto/trees.py) built 2,500 of 2,500 trees to 1,989 nodes from it. `indep` uses fewer joins
than the proof (no shared node where one side is bare, and no cap row turned round), so the table was grown to close without those two.

```sh
xz -dc src/lobster/deg4/small/rows.txt.xz > /tmp/r.txt && g++ -O3 -march=native -std=c++17 -o /tmp/indep src/lobster/deg4/auto/indep.cpp && /tmp/indep 012abcde /tmp/r.txt
```

## How it was found (grow, do not cut)

[`grow.cpp`](grow.cpp) gives a word a chain from the big table that uses as few not-yet-chosen rows as possible; [`collect.cpp`](collect.cpp) is reader B's
walk made to go on after a refused word and list them; [`grow.sh`](grow.sh) alternates the two until none is refused. It starts from the 51 rows of one letter.
What mattered, in order of effect:

| Choice of rows | rows at closure |
|---|---|
| fewest new rows per word, shorter preferred | about 20,600 to 23,600 |
| rows that many refused words could use made cheaper (`-p`) | about 20,200 |
| run again, preferring rows that earlier closed tables chose (`-P`), generation 2 | 15,287 |
| generations 3 and 4 | 14,393; 14,039 |
| the same under `indep`'s narrower joins (`-E`, `NOE=1`), then the words to 27 nodes added | 13,844; **14,096** |

(Sizes before the last step close Lemma A only. The runs are not exactly repeatable: the order of refused words depends on the threads. The committed table is the evidence.)

**Not a minimum.** Dropping rows by trial was tried on an earlier table of 20,159 rows: 85 of the first 201 rows tried could go, at about half a row a
second. It was not run on the final table.

## What a proof assistant would need (not started)

* 14,096 rows, each tested from the definition.
* An automaton of 9,357 nodes made from them (merged prefixes, rows read both ways).
* About 171,000 states, each a set of 12 entries on average (at most 24) with a kind and a size; for each, eight successors (about 1.4 million steps), each
  shown to be covered by a listed state.
* The expensive part would now be Lemma B (i), 236 million words to 27 nodes. A walk over states that keeps the exact node count below 28 should replace it;
  that is not written.
