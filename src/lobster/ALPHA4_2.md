# Degree-4 lobsters: one branch of two may now be anything (28 Dec 2026)

**The letters `0123abcde`: now Proved** (README §43.6, last part; [`lobster_deg4_nine_letters_B.md`](../../notes/proofs/lobster_deg4_nine_letters_B.md)); the exceptions are 30.

**Result (Observation: a computer argument for every size; two programs; referee A passed, no reader B).** Take a lobster with at most 4 edges per node in which
**every spine node with two branches has a single leaf as one of them.** It has an α-labelling unless it has the parity property of [`DEG4.md`](DEG4.md) §2 (then it
has none) or is one of 30 trees of 8 to 15 nodes ([referee A](../../tools/meet/referee/alpha4_2_onA.md): those of the
[201 listed trees](deg4/exceptions.txt) that lie in the class). This is the letter set `0123abcde`, and it settles the
[Conjecture of `DEG4.md`](DEG4.md) for it. It contains the class of [`ALPHA4.md`](ALPHA4.md) (`012abcde`), where the other branch could have at most 2 leaves below it.
Since this session ran, the `012abcde` result has been entered as Proved ([README §43.6](../../README.md), with 24 exceptions for that class; proof in
[`lobster_deg4_one_file_B.md`](../../notes/proofs/lobster_deg4_one_file_B.md)); this page's added letter `3` passed referee A on 29 Dec 2026, not yet reader B. The full Conjecture is **not** settled: a spine node with two branches, neither a single leaf, is not covered. **No counterexample was found.**

*Prior work:* the literature was not searched in this session (the referee brief of `ALPHA4.md` asks for it).

![a lobster of this kind with its α-labelling, as a tree and as a linear diagram](../../figures/lobster_deg4_twoarm.png)

## Words

As in [`ALPHA4.md`](ALPHA4.md) and [`DEG4.md`](DEG4.md). New here:

| Handle | Plain meaning | Example |
|---|---|---|
| letter `3` | two branches at the spine node: a single leaf, and a node with 3 leaves | second spine node of the picture |
| first stretch | a stretch that begins with the first end leaf of the spine (`T` row) | the start of every word |
| smallest-first walk | the walk of `ALPHA4.md`, following the state with the fewest rows part-way next instead of going letter by letter | |

## The argument

That of [`ALPHA4.md`](ALPHA4.md), unchanged (the same joins, dropping rule and excuses; nodes ≤ 27 by the Observation of `DEG4.md` §3 and §8), with 80,392 more
rows. The walk ends and no word is refused.

**By hand:** the joins, the parity obstruction, why dropping larger sets is safe. **By machine only:** the rows, the walk, the trees of at most 27 nodes.

## Checks

| Check | Result |
|---|---|
| Every new row from the definition ([`check_rows.py`](deg4/check_rows.py)) | 80,392 rows, 0 wrong |
| [`walk.cpp`](deg4/auto2/walk.cpp) (trie and joins of `auto.cpp`, its own walk) | 2,595,459 states, **0 refused**, 86 s |
| Second program [`indep.cpp`](deg4/auto/indep.cpp), unchanged (own trie, joins and walk) | 10,035,853 states, **0 refused**, about 40 min |
| Whole trees built from the rows and tested from the definition ([`trees.py`](deg4/auto/trees.py), 2,000 random and 500 periodic words, up to 2,000 nodes) | 2,500 built, 0 wrong |

Rows: the frozen rows of `ALPHA4.md` plus `deg4/auto2_rows_28dec.txt.xz` in the scratch store (80,392 rows, SHA-256 unpacked
`7e5d65f37041f1bf6ba0925e057f76986d10afe627c71e285f4ad17160f97b55`). Again: [`run.sh`](deg4/auto2/run.sh) (its steps were run one by one here; the script
itself was not run from start to end). The list of kept states was not saved; the second program recomputes it.

## How the rows were found

[`grow.py`](deg4/auto2/grow.py): walk; for every refused word ask for a block on **every** end of it, from each place the letters before reach (not only the
shortest end, as [`loop.sh`](deg4/auto/loop.sh) does); repeat. Refused words by round: 751, 735, 555, 363, 237, 253, 164, 95, 77, 49, 23, 29, 18, 7, 6, 5, 6, 4,
2, 2, 3, 2, 1, 2, 1, 1, 0. Near the end the survivors all ended in `b30e`; two batches asking for every end block
with such endings were added by hand (603 rows, then 62,971 rows with up to four letters in front, from places 0 to 7). So most of the 80,392 rows are from
the second batch, and many are probably not needed.

## The other letters (open)

With the rows above, words refused at the first walk: adding `4`: 2,086; `5`: 1,507; `6`: 1,669; `7`: 9,367 (not comparable with each other in size of class).
The loop for `0123abcde5` was stopped by the clock after 13 rounds: 1,507, 1,054, 1,070, 665, 677, 464, 422, 420, 424, 382, 537, 550, 473. Not closed; no tree without
a labelling appeared.

## All 15 letters: not closed, and what was learned

* **The far ends were missing.** A first stretch read backwards finishes a word, but the automaton only used it at the start. It is also an ordinary row
  (`B f e+w q`), so this needs no new code ([`toB.py`](deg4/auto2/toB.py), [`toT.py`](deg4/auto2/toT.py)). Reading words from both ends (the brief's point 1) is then part of the one automaton.
* **Smallest set first.** The full walk closes in seconds (685,268 states, 14 s) instead of millions of states held level by level.
* **Searching from the far end** finds first stretches the forward search misses: 59 of 83 sampled long ones against 11 (not at equal effort: 300 restarts against 20) ([`astb.cpp`](deg4/auto2/astb.cpp); the sample run is not a committed command).
* **The refused list did not fall** over eight rounds of adding rows ([`loop.py`](deg4/auto2/loop.py), changed between rounds, so not reproducible as one command):
  17,072, 14,500, 14,479, 14,145, 17,503, 17,194, 17,239, 19,048. That meets the brief's end condition. **What they share:** one long beginning after which only a few
  places survive (in one round 13,733 of them began `05eba08de`), followed by many different endings. Counts of refused words are one representative per state
  followed, so they depend on the order of the walk and are not comparable with the 29,103 of `ALPHA4.md`.
* Adding millions of rows at once makes the walk of the closing letter sets much slower (more distinct states). A small base plus only the rows asked for works.

**Next step, if wanted.** `grow.py` letter by letter: `0123abcde5`, then `6`, `4`, `7`, `8`, `9`.
