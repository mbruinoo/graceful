# The 64-sum mask (24 Dec 2026)

**No theorem is affected.** A tree with n nodes has n − 1 edge sums. Several programs keep them in one 64-bit number and write "all sums" as `(1ull << (n-1)) - 1`. At n = 65 this comes out as 0 instead of 64 ones. Every recorded search with such a mask, in a program a theorem rests on, had at most 64 nodes, except in the A′ programs, where every labelling is tested again without masks.

Found by the caterpillar worker in the run for [surplus 2](../../../../src/catpos/SURPLUS2.md). Reader B's files are unchanged; [`wide.h`](wide.h) here is the patched copy (two places; good to 65 nodes, not beyond).

## What the zero mask does in `../wide.h`

*Only a false "impossible".* `rec` begins with "no sum left", so no node next to a placed one can be placed, and it answers 0. `valid()` compares a non-empty set of sums with 0 and answers "no", also to right labellings. Neither can say "met" wrongly.

*Shown* ([`forced.cpp`](forced.cpp), [log](log.txt)): the word 1^32 0 (65 nodes, first spine node on place 0) has the zigzag as a labelling. The old search says impossible, the patched one finds a labelling.

## Reader B's check of Theorem U, before and after

The search is called in `base.cpp` (run at 14 to 32 nodes), `places.cpp` (14 to 30) and `dem.cpp` (32 to 64). `sweep.cpp`, `lemma2.cpp` and `lem1.cpp` include `wide.h` but never search. So **no recorded size is affected**. Rerun all the same ([`run.sh`](run.sh), [log](log.txt)):

| run | before | after | recorded |
|---|---|---|---|
| `sweep` 65 nodes, pairs without a cut (nothing to search) | 0 | (same program) | 0 |
| `dem` 64, 63, 62, 61, 60, 59, 58, 57 | 0 not by a cut, 0 open | the same | the same |
| `dem` 56 and 54, demands left to the search | 80 and 184, 0 open | 80 and 184, 0 open | the same |
| `base` 26 and 27, unsettled | 774 and 326 | 774 and 326 | the same |
| `places` 22 and 24, missing | 0 | 0 | 0 |
| *new:* 200 random words of class U at 65 nodes, every node, search only: 6,489,602 demands | 0 met | **all met** | – |

(The number of labellings differs a little from run to run, as the random order depends on the threads.) 187 of the labellings at 65 nodes were tested by separate code.

## The same pattern in the other programs

| theorem | programs with a mask of all sums | largest size they searched | what a zero mask would do | affected |
|---|---|---|---|---|
| evenly leafed | referee A `work_catpos_A/base.cpp` | 33 (tables); to 53 only cuts, 0 left to search | false "none" | **no** |
| same side | B `check_sameside/search.h` | 58 (8 pairs; runs to 61, nothing to search) | false "none" | **no** |
| same side | `src/catpos/cover.cpp`, `base.cpp`; referee A | 61 | no such mask | **no** |
| wider class U | B `wide.h` | 56 (runs to 64) | false "none" | **no** |
| wider class U | referee A `core.h`, `core64.h` | 64 | false "none"; labellings tested without masks | **no** |
| wider class U | writer `unify.cpp`, `mid.cpp` (through `search.h`) | 64 | false "none"; labellings tested without masks | **no** |
| A′ | B `ap.h` (`Srch`) | up to 110 nodes in `fam`, `settle` | pruning is lost; from 66 nodes on a repeated sum could pass inside the search, but `verify` (sets, no masks) tests every labelling | **no** |
| A′ | B `tail_second.cpp` | 32 | here `used == all` would be true at the start: a false "met" inside the search; its own `verify` follows. Arrays end at 40 nodes | **no** |
| A′ | writer `basesettle.cpp` (through `search.h`) | 49 | false "none"; labellings tested without masks | **no** |
| A′ | referee A `sum_A`, `base_A` | – | vectors, no such mask | **no** |
| surplus 2 (Conjecture) | writer `mid.cpp` | 65 | one pair falsely open | **was**, corrected in [`small2.sh`](../../../../src/catpos/small2.sh), pair settled |

## A relative of it: words with more than 64 letters

Some programs keep the *word* in 64 bits. In class S and class U a word can have 64 letters from 95 nodes on (that still fits), 65 letters from 96 (S) or 97 (U).

* *Same side:* the writer's `sweep.cpp` ran to 98 nodes, so its lines at 96 to 98 may misread the few words of 65 or 66 letters. The theorem uses it to 95 only; from 96 on the proof is by hand.
* *Wider class U:* referee A's `pre.cpp` ran to 106 nodes and could misread a word of 65 or more letters from 97 nodes on. Only size 97 matters. There the writer's programs and B's `sweep.cpp` keep words as strings, so two separate programs remain at 97. Not rerun.
* *A′:* `walk.cpp` ran to 107 nodes. It keeps only short beginnings as words; the hand part needs it to 65 nodes, where words have at most 49 letters.

Read from the code and the logs; the referee programs were not run again.
