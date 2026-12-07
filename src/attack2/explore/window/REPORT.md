<!-- Helper hand-back, saved verbatim by the coordinator. -->

The window is **not fully closed**: every even k and k = 6m+3 now have explicit blocks, but the odd values k = 4m+3 … 6m+1 are still open.

- **Proved** (family E, below): for every m ≥ 1 and every **even** k with 4m+2 ≤ k ≤ 6m+4, there is an explicit top block of k legs of length 2 at offset m. This covers the whole even part of the window 4m+3 ≤ k ≤ 6m+4.
- **Proved** (family R3): for every m ≥ 1, an explicit top block exists for **k = 6m+3**.
- **Open:** odd k = 4m+3, 4m+5, …, 6m+1. That is m values of k for each m, and 1830 of the 3780 cases with m ≤ 60. There is no explicit family for them yet. Solver blocks exist for individual cases (see Observations).

So "a top block exists for every m ≥ 1 and every k ≥ 2m+1" now depends only on the odd k in [4m+3, 6m+1].

## Family E(m,u): even k = 4m+2+2u, 0 ≤ u ≤ m+1 — Proved

The proof rests on the Proved explicit solution of CP(h,s) in `../cpsum` (cpsum.solve, refereed there).

**Setup (BB frame).**
- Let t = 2m+1+u, so k = 2t, and n = 2m+1−u.
- X = [m+1, m+t] are outers, and P is a t-set inside the region above X. Use relative coordinates r = label − (m+t), so the region is [1, 3t].
- Two bijections α, β : P → X give the legs:
  - for each p: a difference leg (outer p, d = β(p), inner p − β(p));
  - and a sum leg (outer α(p), d = p, inner p + α(p)).
- Outers are X ∪ P and the d's are also X ∪ P, so the condition "set of d's = outer set" holds by construction.
- d < u holds on every leg:
  - difference legs: the inner lies above X, so it exceeds x = d;
  - sum legs: the inner is p + x > p = d.
- The labels are exactly [m+1, m+2k] if and only if P, D := P−β and S := P+α tile [1, 3t].

**Mirror.** Let μ(r) = 3t+1−r. If P is μ-invariant, setting α(μ(p)) := β(p) gives μ(p) + β(p) = μ(p − β(p)), so S = μ(D). It is then enough that D, P and μ(D) tile [1, 3t].

**The construction** (relative coordinates for P and D, absolute values for X):
- **Wing G:** g_i = m+2i ↦ m+i for i = 1..u. Differences are exactly i, giving [1, u].
- **Wing G′ = μ(G):** g′_i = 3t+1−m−2i ↦ m+t+1−i. Differences are t+u+1−i, giving [t+1, t+u].
- **Core:** P_mid = [t+u+1, 2t−u], which has n elements, maps onto X_mid = [m+u+1, m+u+n] by t+u+i ↦ m+u+n+1−σ(i). Here σ solves CP(m,u): {i+σ(i)} = [n+1−m, n+1+m] \ {n+2−u, n+4−u, …, n+u}.
  - The core differences are (2u−m−1) + (i+σ(i)).
  - That set is [u+1, t] \ {m+2, m+4, …, m+2u}, which is [u+1, t] \ G.

**Bookkeeping.**
- D = [1,u] ∪ ([u+1,t] \ G) ∪ [t+1,t+u] = [1, t+u] \ G.
- P = G ∪ [t+u+1, 2t−u] ∪ μ(G) is μ-invariant.
- Since G ⊂ [u+1, t+u], the sets D, G, P_mid, μ(G) and μ(D) tile [1, t+u] ∪ [t+u+1, 2t−u] ∪ [2t−u+1, 3t] = [1, 3t].
- The images of β are [m+1, m+u], X_mid and [m+t+1−u, m+t], which tile X. The images of α are the same values, reached through μ.

**Ranges used.**
- G ⊂ [u+1, t+u] needs m+2u ≤ t+u, that is u ≤ m+1.
- CP(m,u) is solved for 0 ≤ u ≤ m+1.
- u = 0 gives k = 4m+2. The window needs u = 1..m+1, giving k = 4m+4..6m+4.

**Code and check.** `even.py`, function `E_legs(m,u)`. Observation: all 45750 blocks with m ≤ 300 and 0 ≤ u ≤ m+1 pass the definition check, with no failures (`log_even300.txt`).

**Picture.** Two short combs (G, G′) sit at the two ends of the region, with a CP-solved middle block that skips exactly the comb teeth. It is mirror-symmetric, so only the difference half needs drawing.

## Family R3: k = 6m+3 — Proved

**Construction.**
- Let K = 2m+1 and φ(i) = (c+m+1 if c ≤ m else c−m) − (m+1), where c = i+m+1 ∈ [1, 2m+1].
- Then i ↦ i+φ(i) permutes [−m, m]. On the two runs of c it is a translation by ±.
- For i ∈ [−m, m], take the three legs (3K+i+φ(i), K+i), (6K+i+φ(i), 2K+i) and (5K+i+φ(i), 4K+i).

**Bookkeeping.**
- Outers are K+[−m,m], 2K+[−m,m] and 4K+[−m,m], i.e. [m+1, 5m+2] ∪ [7m+4, 9m+4].
- The d's are 2K+φ, 4K+φ and K+φ. These are the same three bands, because φ permutes [−m, m].
- Inners are 3K+[−m,m], 6K+[−m,m] and 5K+[−m,m], i.e. [5m+3, 7m+3] ∪ [9m+5, 13m+6]. Together with the outers this is exactly [m+1, 13m+6].
- d < u holds because each inner is at least the d plus the outer.

**Notes.**
- This is the width-K fattening of the offset-0 block (3-cycle 1→2→4, inners 3, 6, 5). It coincides with topblock2's two-run rotation.
- Code: `r3.py`. Observation: m = 1..300 check, with no failures (`log_r3.txt`).

## Coverage map, m ≤ 60

From `coverage.py 60 1`, with every block rebuilt and checked; the output is in `coverage60.txt`. Each row covers k = 4m+3 … 6m+4. Legend: E = family E, R = R3, . = no explicit family.
```
  1 .ERE
  2 .E.ERE
  3 .E.E.ERE
  ...
 60 .E.E. ... .E.ERE
cases 3780, uncovered 1830 (exactly the odd k in [4m+3, 6m+1]), failed checks []
```

## Odd k: what is known (Observations)

- **Solver blocks exist** for k = 4m+3 with a loop (outer 3m, inner 6m, d = 3m) and X = [m+1, 3m+2] \ {3m}:
  - m = 3: P = {19, 20, 22..26}.
  - m = 6 and m = 7: each has a 10-piece BB solution (not proved minimal). These are in `log_odd6.txt` and `log_odd7.txt`; each block was asserted with `core.check`.
  - These solutions show a period-3 comb structure: difference pairs e, e+1 ↦ x, x−1, with every third x skipped. That suggests any parametric odd family will split by m mod 3.
- The earlier README Observation that odd blocks exist for small m (m ≤ 9) is unaffected.

## Dead ends (kept)

- **E shifted for odd k:**
  - Swapping one X value for m+t+1 and shifting P by 1 cannot cover the top label: the bookkeeping forces z = (m+4t+2)/2 > m+t.
  - Keeping E's difference side fixed (`oddfromE.py`) is infeasible.
- **Symmetric odd designs:**
  - A symmetric loop pair needs u ≡ 2 (mod 3).
  - A central loop or a central XX inner is impossible in the window.
  - α = β∘μ ± 1 with the XX leg at the ends forces t = 2m (`oddsym.py`, `oddxx*.py`).
- **Loop inner right above X:**
  - This reduces to an E-type problem with X holed at z = (m+t+2)/2, which needs m+t even.
  - The solver finds it at m = 4 only for k = 23–27. It fails for k = 4m+3 and 4m+5 (`bbloops.py`, `bbrot.py`).
- **Loop at 3m for k = 4m+3** (`bbloops2.py`): feasible. The guessed interval hypothesis (S = [7m+6, 9m+6], D = [3m+3, 5m+2] ∪ {d*}) fails the sum condition for m ≥ 4 (`h43.py`).
- **Middle-hole ansatz H** works only for v ≲ m/3 (`hd.py`, `hdshow.py`).
- **The +1 loop cap does not apply:** E blocks have only the split T = m+t, and it has large excess (`splits.py`).
- **Earlier comb families** B5c, BB1 and BB3 (`fam.py`) are all superseded by E.

## Ideas not yet tried for odd k

- An E-like frame whose core is a CP instance with one value replaced by an outlier (from the loop-at-bottom reduction above).
- Deforming R3 downward by 2w legs.
- Per-residue (m mod 3) comb templates fitted to optimal solver data at m = 6..9. The solver did not converge for m ≥ 8 on this loaded machine.

## Files (all in /home/user/graceful/src/attack2/explore/window/)

- **Main:**
  - `core.py`: definition checker and CP-SAT model.
  - `fam.py`: `legs_from` and early combs.
  - `even.py`: family E.
  - `r3.py`: R3.
  - `coverage.py`: coverage map.
- **Logs:** `log_even300.txt`, `log_r3.txt`, `coverage60.txt`, `log_odd6.txt`, `log_odd7.txt`, `log_sym8.txt`, `log_sym9.txt` (partial).
- **Exploration and dead ends:** `bb.py`, `bbp.py`, `bbgen.py`, `bbloops.py`, `bbloops2.py`, `bbrot.py`, `cpcore.py`, `fixp.py`, `gadgets.py`, `gmin.py`, `h43.py`, `hd.py`, `hdshow.py`, `oddfromE.py`, `oddloop.py`, `oddsym.py`, `oddxx.py`, `oddxx_run.py`, `pieces.py`, `probe1.py`, `splits.py`, `sym.py`, `two.py`.

No binaries or __pycache__ are left, and none of my processes are running.
