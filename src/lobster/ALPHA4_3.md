# Degree-4 lobsters, letters `0123abcde` with a small table; letter `5` does not close (29 Dec 2026)

**The letters `0123abcde`: now Proved** (README §43.6, last part; [`lobster_deg4_nine_letters_B.md`](../../notes/proofs/lobster_deg4_nine_letters_B.md)); the exceptions are 30.

**Result (Observation: computer argument, two walks, one session; referee A passed, no reader B).** The letter set `0123abcde` of [`ALPHA4_2.md`](ALPHA4_2.md)
(a lobster with at most 4 edges per node in which every spine node with two branches has a single leaf as one of them) closes with a table of
**31,166 rows** ([`deg4/auto3/rows_0123abcde.txt.xz`](deg4/auto3/rows_0123abcde.txt.xz), 278 KB) in place of about 5.5 million. Both walks refuse no word.
The statement itself is not new in this notebook; the table is. The exceptions are the parity family and
30 trees of 8 to 15 nodes ([referee A](../../tools/meet/referee/alpha4_2_onA.md)). The full [Conjecture of `DEG4.md`](DEG4.md) is **not** settled. No counterexample was found.

![a lobster of this kind with its α-labelling](../../figures/lobster_deg4_twoarm.png)

## Words

As in [`ALPHA4_2.md`](ALPHA4_2.md). New here:

| Handle | Plain meaning | Example |
|---|---|---|
| forced start | a beginning of the spine after which only one place is open for the next block | `05`: two single leaves, then one leaf and a path of 2 nodes |

## Checks (`sh src/lobster/deg4/auto3/check.sh`)

| Check | Result |
|---|---|
| Every row from the definition ([`check_rows.py`](deg4/check_rows.py)) | 31,166 rows, 0 wrong |
| [`collect.cpp`](deg4/auto3/collect.cpp) (reader B's walk, extended to 15 letters) | about 367,000 states (varies with the number of cores), 0 refused, seconds |
| Second walk [`indep_b.cpp`](deg4/auto3/indep_b.cpp): `auto/indep.cpp` with the two joins of the proof file it left out | 2,195,811 states, 0 refused, about 10 minutes |
| 2,500 whole trees built from the rows, to 1,995 nodes ([`trees.py`](deg4/auto/trees.py)) | all built |

`indep_b.cpp` is a copy of the second program changed by this session so that both walks use the same joins; the joins are those of
[`lobster_deg4_one_file_B.md`](../../notes/proofs/lobster_deg4_one_file_B.md). Rows with a place above 31 are dropped by the first walk.

## How the table was found

Grow, do not cut, as in [`deg4/small/`](deg4/small/README.md): start from the 14,096 rows for `012abcde`, walk, give each refused word a chain from the big table
([`grow.cpp`](deg4/auto3/grow.cpp), 15 letters) using few new rows, repeat; add whole-tree rows for the last few words. The big table was the frozen rows,
the 80,392 rows of `ALPHA4_2.md` and some new ones; it is not needed to check the result.

## Letter `5` (open)

On top of the table above, every word of at most 4 letters containing `5` was asked for, from and to places 0 to 6, and the first stretches starting `05`, `d5`,
`e5` to 4 further letters. The loop did not converge in about 40 rounds: in the last one 36,000 words were refused, **35,851 of them beginning `050`**
(for example `050ede0d5eeeeee050e0eadab0eedec…`). `05` is a forced start: after `0` only one place is open. This meets the brief's end condition for `5`.
No word was shown impossible.

## Letter `4` (open)

Same start (words of at most 4 letters containing `4`; first stretches starting `04`, `d4`, `e4` to 4 further letters). After 61 rounds the last one refused
35,132 words, **34,998 of them beginning `ec0`** (for example `ec0c0a0cecde4eebcdb…`). Such a beginning stays for a long while close to the parity family
([`DEG4.md`](DEG4.md) §2), where little room is left at each join; that this is the cause is a guess, not checked. No word was shown impossible.

**What `4` and `5` share:** one forced beginning (`ec0`, `050`) under which almost every refused word lies, with many different endings. The counts are one
word per state the walk keeps, so they are not numbers of trees. The loops were stopped by the clock; for `3` the count also stayed flat for about 60 rounds
before it fell, so flatness alone does not show that `4` or `5` cannot close. Letters `6` to `9` were not tried. The working scripts for `4` and `5` were not kept.
The next thing to try: ask for rows that leave the shared beginning with more places (from the node where `ec0…` or `050…` narrows to one place).
