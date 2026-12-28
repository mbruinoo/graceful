# The table behind README §43.6 (lobsters with nodes of 4 edges)

`rows.txt.xz`: 1,943,698 labelled stretches, 10.9 MB packed, 92 MB unpacked. SHA-256 of the unpacked file:
`779e2a91da26738f5a7dceaaa5e29f4a9c53a89416a344cced3dce14ac1775e2`. What a line means: [the proof, §4](../lobster_deg4_one_file_B.md).
Made by this notebook's own searches ([`ALPHA4.md`](../../../src/lobster/ALPHA4.md)); cut to this size by referee A. Data, CC BY 4.0 ([licence](../../../LICENSE.md)).

To check the proof's machine part from this repository alone (4 cores, 16 GB of memory):

```sh
W=$(mktemp -d); cp -r tools/meet/referee/work_alpha4_B/. $W; xz -dc notes/proofs/lobster_deg4_table/rows.txt.xz > $W/rows.txt; cd $W
sha256sum rows.txt
python3 -I check.py rows.txt                                       # every line from the definition: 0 wrong, 20 s
g++ -O3 -march=native -std=c++17 -pthread -o walk walk.cpp
./walk rows.txt walk edabc012                                      # Machine Lemma A: 0 refused, 5 minutes
./walk rows.txt words 27 m27.txt; sort m27.txt | cmp - <(sort missed27.txt)   # Machine Lemma B (i): the same 269 words, 1 minute (bash)
```

Run in full from this copy on 28 Dec 2026: 0 wrong, 0 refused, the same 269 words. The number of states followed differs a little from run to run
(4,863,473 here, 4,862,922 in the proof file), because the threads meet the states in a different order; the verdict does not.
