# The full fork `k`: the eleventh letter closes (29 Dec 2026)

**Now Proved** (computer-assisted): README §43.7, clean proof in [`cubic_three_steps_eleven_B.md`](../../../notes/proofs/cubic_three_steps_eleven_B.md).

**Result (Observation: a computer argument for every size; [referee A](../../../tools/meet/referee/three_steps_k_onA.md), no reader B yet).** Take a tree with at most 3 edges per node and a path P, from leaf
to leaf, such that every node is within 3 steps of P. It has an α-labelling, at every size, except five small lobsters (8, 9, 10, 10, 12 nodes: `abee`,
`acee`, `acae`, `aceee`, `acbee`, the same five as with ten letters) and the parity trees (`ebee`, `ebebebee`, …: 7, 15, 23, … nodes), which have none.
One such path is enough: there is no further condition on P. This is [`../THREE_STEPS.md`](../THREE_STEPS.md) without its exception
for the full fork `k`. Words, rows, the ring join and the walk over all words are exactly as there; only the table of rows is new.

## Checks ([`check11.sh`](check11.sh), no scratch store needed)

| Check | Result |
|---|---|
| Every tree of the class to 22 nodes, complete search, [`../small.cpp`](../small.cpp) | 368,386 trees; without an α-labelling: the 5 lobsters and the parity trees of 7 and 15 nodes |
| Rows of [`rows11.txt.xz`](rows11.txt.xz) (147 KB), each from the definition | 17,610 rows, 0 wrong |
| [`../walk.cpp`](../walk.cpp), all eleven letters | closed, 0 refused |
| [`../indep.cpp`](../indep.cpp), second walk (same author as the first) | closed, 0 bad |
| 1,000 whole trees of 23 to 1,002 nodes built from the rows and tested | 1,000 built, 0 wrong |
| All words to 22 nodes, spelled by rows or searched (`check.py small`) | the same 7 trees without a labelling |

The same for the ten letters alone: [`check10.sh`](check10.sh) on [`rows10.txt.xz`](rows10.txt.xz), **11,610 rows** instead of 4,818,423 (the walk takes
seconds instead of minutes). It is what a Lean proof would take as input.

**By hand:** §1 and §2 of `THREE_STEPS.md`. **By machine only:** the rows, the walk, and the trees of at most 22 nodes.

## How it was found

1. **Small ten-letter table.** [`grow.cpp`](grow.cpp): for each word, a chain from the big table using as few new rows as possible; walk; add chains for
   the refused words; repeat until 0.
2. **A full base of short `k` rows.** `rows 4 9 eabcdfghijk k` ([`../rows.cpp`](../rows.cpp)): 214,072 rows for all words of at most 4 letters that contain
   `k`, places 0 to 8 (20,895 requests have none, 12,434 undecided), about 70 s on 4 cores.
3. **Widen beginnings** ([`widen.cpp`](widen.cpp), the helm's first reading): in a refused word, wherever fewer than 6 places are reached after some letter,
   add rows ending there. [`loop.sh`](loop.sh) repeats walk and widen ([`../fix.cpp`](../fix.cpp) if widening adds nothing): from the ten-letter table plus
   step 2, 56 rounds, 12,826 rows added, 0 refused, under 7 minutes.
4. **Shrink** with `grow.cpp` again: 17,610 rows.

**What the earlier rounds lacked** (1,430 to 1,859 refused, not falling): as far as seen here, short `k` rows. With the full base the first walk refused
40 words. In a refused word of a sparse table no place at all was reached for ten letters in a row.

**Dead ends.** A sparse table with `k` rows chosen only for known words: about 71 refused, then one new word per round. A search that swaps two numbers of
one colour ([`ls.h`](ls.h), [`cmp.cpp`](cmp.cpp)) finds fewer rows than the backtracking search for the same time (31 of 109 it left open).
