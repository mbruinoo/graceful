# Files to deposit with the note

The nine files of §8 of [the note](note.md). They are in the private scratch store; with a copy of them a reader
needs no store access. **Four of them are in this repository since 29 Dec 2026** ([`data/`](data/README.md)): the two `deg3/` files and
the two `lob_tails_refA_blocks` files, the four that no check remakes. The author chose this for now; a deposit with a DOI (Zenodo) is
planned for publication, or sooner if the files make the repository slow or costly.

**Use.** Keep the two folder names (`deg3/`, `lobster/`) under one folder, say `DATA`, and give its absolute path:

```sh
SCRATCH_DIR=/path/to/DATA tools/check_all.sh quick
```

The same variable works for each `run.sh` on its own (`tools/scratch/scratch.py get` then copies from the folder).
`check_all.sh` first compares the files with [`DEPOSIT.sha256`](DEPOSIT.sha256). To collect them from the store:
`python3 tools/scratch/scratch.py get NAME DATA/NAME` for each name below.

The check IDs are those of `tools/check_all.sh list`; they are names only and do not follow the note's theorem numbers. "Yes, by the check" means a command of the repository makes
a file the check accepts; it need not be the same bytes, so the SHA-256 names the file that was read, not the only good one.

| File | Bytes | What it is | Read by | Can a script remake it? |
|---|---|---|---|---|
| `lobster/lob_anyletters_B_blocks.gz` | 2,318,752 | 233,386 labelled blocks and short words, one per line | `t3a`; `t4-make`, `t4-early-make` | **Yes, by the check:** `MAKE=1 sh notes/proofs/check_lobster_anyletters/run.sh DIR` (`DIR/BLOCKS`; check `t3a-make`). The new list need not be the same bytes. |
| `lobster/lob_anyletters_B_labels.gz` | 1,073,093 | 110,305 stored labellings, one per line | as above | **Yes**, the same command (`DIR/LABELS`). |
| `deg3/certificate.gz` | 9,009,952 | the first writer's certificate for letters 0123: 604,139 blocks (`B` lines) and 29,923 labelled cut pieces (`C` lines) | `t3b` | **Not by any check.** By the first writer's programs, [`DEG3.md`](../../src/lobster/DEG3.md) §10 (the block table takes about 50 minutes; then `drive`, then `places 4 < cert > certificate`). Not rerun for this page. |
| `deg3/readerB_labels.gz` | 8,206,107 | reader B's 622,290 labellings, one per line | `t3b` | **No script.** Made with `src/lobster/deg3/one.cpp` on lists of open pairs ([proof file](../proofs/lobster_deg3_27dec.md) §12); the lists were not saved as a script. |
| `lobster/lob_tails_refA_blocks.gz` | 6,912,290 | referee A's 119,549 labellings with a repeatable block, 73 to 80 vertices | `tails` | **By a referee program, not by the check:** `loops` in [`work_lobster_tails_A/`](../../tools/meet/referee/work_lobster_tails_A/), `D=6 ./loops 73 80 11 4 cert.txt 57 72 2400`, then gzip `cert.txt` ([report](../../tools/meet/referee/lobster_tails_A.md), about 8 minutes). Not rerun for this page. |
| `lobster/lob_tails_refA_blocks59.gz` | 9,777,940 | the same for 59 to 72 vertices, 191,544 labellings | `tails` | The same program: `D=6 ./loops 59 72 11 4 certm.txt 53 72 1500`. Not rerun for this page. |
| `lobster/lob_tails_B_small.gz` | 14,617,100 | reader B's 764,730 labellings of small tail trees, 19 to 58 vertices | `tails` | **Yes, by the check**, given the two files above: `MAKE=1 sh notes/proofs/check_lobster_tails/run.sh DIR` writes `DIR/new_small` (gzip it). Check `tails-make`. |
| `lobster/lob_middle_low_B_small.txt.xz` | 1,267,376 | 251,039 labellings of end pieces of 11 to 18 vertices | `t4` | **Yes, by the check**, given the first two files: `MAKE=1 sh notes/proofs/check_lobster_middle_low/run.sh DIR` (`DIR/small.txt`; check `t4-make`). |
| `lobster/lob_middle_B_end.tgz` | 1,059,042 | end tables of the 1,000-place form: `e0`, `e13`, `e16`, `e19`, `e23`, each `.tree`, `.small`, `.core` | `t4-early` | **Yes, by the check:** `MAKE=1 sh notes/proofs/check_lobster_middle/run.sh DIR` (check `t4-early-make`). |

**SHA-256**

```
c4c31fe096f01a7292a14f9aa1d4764337d4724acb7109d0ddad167d2a47dac9  deg3/certificate.gz
005bb7658911ac2dd4e73e70c2f7bbb772d4b8f6df223d18360449a1465040f6  deg3/readerB_labels.gz
6823cacd6228866877c2e901e4c8fefea9ab4677cff46d3c700207153b5b18f4  lobster/lob_anyletters_B_blocks.gz
5e8e5bee8f3b10f09d52d49844121e4b2b84c0992b611fba18df9eeefbb3442a  lobster/lob_anyletters_B_labels.gz
6c9d20815d8718f48a5bb8a2a00372fb450216c74ada3b9d3e0f90713253bea3  lobster/lob_middle_B_end.tgz
2495e61c1b5eba655dd3e28de11d815fc3d06e49aa22a81e4621fb12af9ed074  lobster/lob_middle_low_B_small.txt.xz
33187bdc305cbc7685ee4197915dd43b2d496fec21a41e2fbf75e0c02033dc15  lobster/lob_tails_B_small.gz
bed96e64fd24625639a7fa754caed01156af4ab7f033661f3f981000777413c6  lobster/lob_tails_refA_blocks.gz
c900f44b2e1ffa4e454168008d9f049bddbe4dfc6b0d0766a85132727c26d1c9  lobster/lob_tails_refA_blocks59.gz
```

**Total** 54,241,652 bytes.

**One more file, optional.** `lobster/lob_middle_low32.tar.xz` (4,176,336 bytes, SHA-256
`06a64bb3b401a6bcb6a113531d769a85006e601d95f95e28a835a34d782db67c`) is read only by the extra tests of
`check_lobster_middle_low/run.sh` with `TABLES=1` or `TESTS=1` (the first writer's two large tables, and whole
labellings). No theorem rests on it and `check_all.sh` does not ask for it.

Theorems 1, 2, 3, 6, A and B need no file. The records of open demands kept in the store for other readers
(under `surplus2/`, `surplus2_refA/`, `wide/`) are not read by any check.
