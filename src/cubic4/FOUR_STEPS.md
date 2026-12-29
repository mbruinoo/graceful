# Four steps from the spine: not closed (29 Dec 2026)

**Result: the method did not close with any new letter in this unit**, so the largest closed set is still the eleven letters of
[`../cubic3/k/K.md`](../cubic3/k/K.md) (three steps; **Proved**, README §43.7). Nothing here claims anything about four steps. No tree without an α-labelling was found
outside the parity family. One session, not refereed; most numbers below are from intermediate runs whose tables were not kept.

## Two things found by hand that are worth keeping

1. **The spine may be taken to be a longest path.** A longest path stays within 4 steps of every node if some path does (a farther node would give
   three disjoint paths longer than 4 from one point, and no path covers all three). Then the branch at the j-th spine node from either end reaches at
   most j steps. So a word cannot start `ek`, and a four-step branch cannot sit in the first or last three places. This shrinks the first walk a lot (33 letters), though it did not close it
   (built into [`walk4.cpp`](walk4.cpp); it applies to three steps too).
2. **The parity trees with four steps.** The letters are `e` and 66 branches (depth at most 3, at most two children). Only two can be in a parity tree:
   `b` (a child with one leaf) and `p` (branch type (i) of [`letters.py`](letters.py): one child with two children, each with one leaf). The parity words
   are (e x)^t e e with each x = `b` or `p` and **t plus the number of `p`'s odd**. Example: `ebebebepee` (23 nodes) has none, though t = 4 is even.

Branch colour counts give 29 classes among the 66 (`python3 letters.py`).

**Not done:** the complete search of all four-step trees to 22 nodes (step 1 of the brief).

## What was tried, with the curve

| Attempt | Start | End |
|---|---|---|
| 33 letters (one per colour class), all rows for words of up to 3 letters | 1,396,950 new rows (8 minutes); first walk 26,746 states, 40 refused | repair rounds grew past 1.3 million states, hundreds refused |
| the same with the longest-path rule | 25,014 states, 11 refused, 1 s | 389 rounds: 914,005 states, still refusing |
| 15 letters (`l m n s` added) as swaps: keep the old rows in which `c→l`, `d→m`, `i→n`, `g→s` all work ([`univ.cpp`](univ.cpp), [`groups5.txt`](groups5.txt)) | 234,497 rows survive; 8,633 states, 4 refused | infinite families refused |
| 15 letters direct, every variant row kept ([`expand.cpp`](expand.cpp)) | 619,634 rows; 19,617 states, 31 refused | not closed (337,445 states, 76 refused, later more) |
| 12 letters (`l`) direct | 330,258 rows; 32,609 states, 68 refused | 109,636 states, 1 refused at a time; a list of 1,560 refused words of up to 30 letters was still growing |

**Swaps mostly work.** For each of the 55 new branches other than `p` some old letter can be replaced by it in all but 0 to 20 of 300 sampled rows
(mostly under 10); [`choose.cpp`](choose.cpp). A swap in **every** row would cover the new branch with no new walk; it fails on about 0.1 to 2% of rows.
One-letter rows cannot be swapped across colour classes (the two end places add to a number fixed by the class).

## Where it breaks

The refused words come in families: one beginning after which no row ends at any place (for example `ebcl…`), followed by any mix of `e` and `a`.
The number of such words doubles with each letter, so a finite list of exceptions does not help. Rows for the whole beginning (from the first leaf) remove one
family and the next appears. Walking without the restriction to places 0..15, or reading from both ends, has not been tried.

**A next step worth trying:** find the dead beginnings by hand or by a complete search (which beginnings can never reach a place, and why), and treat
those with a second join (the shared-node join of the degree-4 proof) or by reading the word from the other end.

## Files

[`solve4.h`](solve4.h) letters and search · [`rows4.cpp`](rows4.cpp) rows · [`caps.cpp`](caps.cpp) cap rows · [`walk4.cpp`](walk4.cpp) walk ·
[`walk4x.cpp`](walk4x.cpp) the same, listing all refused words (diagnostic only) · [`fix4.cpp`](fix4.cpp), [`widen4.cpp`](widen4.cpp),
[`loop.sh`](loop.sh) repair · [`grow4.cpp`](grow4.cpp) shrink · [`dead.cpp`](dead.cpp), [`prefixes.py`](prefixes.py) dead beginnings ·
[`repl.cpp`](repl.cpp), [`syn.cpp`](syn.cpp), [`choose.cpp`](choose.cpp), [`univ.cpp`](univ.cpp), [`expand.cpp`](expand.cpp) swaps ·
[`exc.cpp`](exc.cpp) label every variant of an exception.
