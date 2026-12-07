<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AX, mixed23 (Lemma D, Theorem M, A1, Lemma T, bottom extension, Theorem B, ladder line): no gap found in any statement. I rederived each argument from the definition of a top block and rebuilt every construction with my own checker. I did not read the helper's code or any referee_* directory. I found two wording fixes and one range hypothesis the ladder line needs stated.

The checker is `src/attack2/referee_mixed23_AX/check.py`. It uses `cpsolve.py`, my own CP-SAT model of CP(h,s). Run it as `python3 check.py 40` (about 18 minutes). Both files are there; `__pycache__` is removed and I built no binaries. Nothing is committed.

`is_block` is the definition: every leg is read from centre 0, lengths must be strictly decreasing outward, and labels and lengths must each be exactly `m+1..m+N`.

**Verdicts**

- **Lemma D: no gap found.** I recomputed the three lengths of a 3-leg as `5m+3+φ`, `3m+2+v`, `m+1+v`, and of a 2-leg as `3m+2+b+ψ`, `m+1+b+v`. The four label intervals tile `[m+1, 5m+2+b]`, and so do the four length intervals. The order inequalities use `v ≤ 2m`, which holds because `a+b = 2m+1`. The edge cases `a = 0` and `b = 0` go through unchanged.
- **Theorem M: no gap found.**
  - `χ(v) = n − σ(v+1)` has displacement `c − (i+σ(i))`, so it realizes `[−m,m] \ C_s`. This uses that `C_s` is symmetric.
  - Since `s = min(a,b) ≤ m`, the cited CP theorem (0 ≤ s ≤ h+1, h ≥ 1) covers it. `s = 0` is included.
  - `m = 0` is handled by the two hand blocks `(2,1)` and `(3,1,2)`, and both are valid.
  - Checked for every `m ≤ 40` and every split `a = 0..2m+1`: 1,722 blocks, each with the correct counts of 2-legs and 3-legs.
- **Lemma T: no gap found.** The hypothesis `x3 > |x3−x2|` is just the original order `L2 > L3`. The cut removes label `H` and length `H` (the leg's first length), nothing else.
- **Family O, as used by A1: no gap found.** I rebuilt O for `m, t ≤ 40` (1,640 blocks) and all are valid. T2 satisfies `H − x2 = x3` and `|x3−x2| = 3m+4t+1 < x3`. Only T2 is cut.
- **Theorem A1: no gap found.** For `m, t ≤ 40`, `t ≥ 1`, I cut T2 and checked 1,640 blocks as valid with exactly one 2-leg and `2m+2t` 3-legs. The case `t = 0` is Theorem M. `m = 0` works: `(1, 2t)` is valid.
- **Bottom extension: no gap found.**
  - The required hypothesis `μ ≥ 1` holds at every use. In Theorem B the last extension runs at offset `m+1 ≥ 1`, even for `m = 0`.
  - The new length `μ` is strictly below the leg's previous last length, which is `≥ μ+1`.
  - Labels and lengths both gain exactly `μ`.
  - The legs used in successive steps are different 2-legs, so each extension still finds a leg ending at the right label.
- **Theorem B: no gap found.**
  - **Bookkeeping.** Since `a0 = a+j`, `b0 = b−j` and `a ≡ j (mod 2)`, `b0` is odd. The key fact (displacement `−(2i+1)` ends at `2(μ−i)`) is correct.
  - **Case `b0 = 0`.** `O_j ⊆ [−μ,μ]` holds because `j ≤ m+1`.
  - **Case `b0` odd, `b0 ≤ μ+1`.** `C_{b0}` is all even, so D2 contains every odd number. Here `a0 ≥ μ ≥ j` automatically.
  - **Case `b0` odd, `b0 ≥ μ+2`.** `a0 ≤ μ−1` is even and `C_{a0}` is all odd. It contains `O_j` exactly when `a0 ≥ 2j`, that is `a ≥ j`.
  - **Checked.** For `m ≤ 40`, `1 ≤ j ≤ m+1`, `a ≥ j`, `b ≥ j+1`, `a ≡ j (mod 2)`, plus `(2m+1+j, j)`: 23,821 + 861 blocks. All are valid with the right counts.
  - **Count.** B plus B2 plus the ladder line is 25,543, matching the helper's number exactly.
  - **Dead end.** The `b0 = 2` impossibility claim is right, because the only displacement set of size 2 is `{±1}`.
- **Ladder line: no gap found, but the range is not stated.**
  - I checked the ladder (README B2 formulas) on its own for `m ≤ 40`; all 40 are valid.
  - Extending legs `i = μ, μ−2, …, μ−2j+2` gives `(2m+2+j, j)`. The ladder line was checked for `1 ≤ j ≤ m+1`, `m ≤ 40`: 861 blocks, all valid.
  - The extension needs `i ≥ 1`, i.e. `j ≤ m+1`. The end labels `2μ−2l` are X-end labels only up to that bound.

**Corrections**

1. State `1 ≤ j ≤ m+1` for the ladder line. The REPORT leaves it implicit.
2. In the Theorem B construction text, `a0 = a+j` and `b0 = b−j` are easy to misread as the final counts. Add one line saying the extensions turn `j` 2-legs into 3-legs, so the final counts are `(a0−j, b0+j)`.

**Cited results and ranges**
- The CP theorem (README §15, 0 ≤ s ≤ h+1, h ≥ 1) covers every `(m, s)` used in Theorem M.
- Theorem B uses `(μ, s)` with `s ≤ μ+1`, which is also covered.
- I did not use the explicit CP rule. My solver found a permutation for every CP(h,s) it was asked for, with `h` up to 81 (`μ ≤ 2m+1`). That supports the cited range but is not a proof of it.
- Lemma D and the extensions never use the CP solution beyond its sum set.

**Other**
- The helper's count 22,952 for Theorem M at `m ≤ 150` equals `Σ(2m+2)` over `m = 0..150`, which is consistent.
- The 22,801 for A1 equals `151²`, so it includes `t = 0`; that is fine, since `t = 0` is Theorem M.
- The REPORT's "Not yet refereed / awaiting second referee" status can become Proved with this second referee, subject to the two wording fixes above.
