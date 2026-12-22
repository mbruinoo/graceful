# The table behind the spine theorem

**What it is.** The finite table that the spine theorem ([`WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/WRITEUP.md) §2–3, README §35) rests on:
307,999 rings and 2,236 last pieces of at most 22 nodes. From them every tree that has a path such that at most 3 further nodes hang at each of its nodes gets a graceful line.

**Replay it** (76 seconds on 4 cores; Python 3 and `xz`, nothing to compile):

```sh
src/blocks/replay.sh             # ends with SPINE THEOREM REPLAYED and exit status 0, or fails
src/blocks/replay.sh controls    # six spoiled tables, each must be refused
```

## The file

| | |
|---|---|
| file | `spine_table.xz`, 2,886,008 bytes; 19,782,081 bytes and 310,239 lines unpacked |
| sha256 of `spine_table.xz` | `ca52d948ff74af5b3480417586a90986707e85372a56398e1c7e34a01cc8ab70` |
| sha256 unpacked | `9f963458a4ee631a14da33093306b2de2d52bc5035f6932dfa167173ffba62f2` |

Made in `src/blocks` by this command (16 minutes, one thread, g++ 13.3.0). Run twice: the same file, byte for byte. With several threads the search is faster and gives another table each time.
Another compiler or library may shuffle differently and give another table too; the theorem needs only this one.

```sh
mkdir -p out; ulimit -s unlimited; g++ -std=c++17 -O3 -march=native -fopenmp -w -o out/spine spine.cpp
OMP_NUM_THREADS=1 RT=2 DM=4 TR=20 LIM=1000 TX=4 T=20000 out/spine out/c8 22 255 "()" "(())" "(()())" "((()))" "((())())" "((()()))" "(((())))" "(()()())"
xz -9e -T1 -c out/c8 > table/spine_table.xz
```

**Format.** Head: `letters` (the 8 branches, each a rooted tree with its root on the spine; they are numbered 0 to 7), `left` (r), `start` and `home` (sets of depths as bits). Then
`R word s d slots` (a ring: first spine node on slot s, last one at depth d) and `C word s slots` (a last piece). The slots are those of the nodes in the order of their opening brackets.

## What the replay found

By [`replay.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/replay.py), which works from the definitions and shares no code with the search or with `check.py`:

| test | count |
|---|---|
| the letters are all the ways to hang at most 3 further nodes at a node | 8 of 8 |
| rings and last pieces, each tested: slots, lengths, throat, first slot, depth | 307,999 and 2,236, 0 wrong; at most 22 nodes; depths 0 to 4 |
| the finite argument, r = 2, home sets {0,1}, {0,3}, {0,2,4} | 654,760 cases, 81,845 states, 569,098 landings, **0 unserved words** |
| longest word followed before a landing or a repeated state | 44 spine nodes |
| every word with at most 13 nodes, built whole and tested | 28,225, 0 wrong |
| random and periodic words, built whole and tested | 400, to 2,974 nodes (200,511 nodes in all), 0 wrong |

By [`check.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/blocks/check.py): the same 307,999 and 2,236 lines correct, the same 654,760 cases, 0 unserved; 60 random trees to 289 nodes, 0 wrong.

Controls (`replay.sh controls`, 6 seconds): 6 of 6 spoiled tables refused: no last pieces; no pieces of 8 or more spine nodes; no piece ending in the hub with three leaves; two slots of one ring exchanged; one depth wrong; one of the 8 branches left out. The first three fail with an unserved word.

These counts belong to this table. The tables of the two referees and the first one of the write-up had other counts; all of them close.
