<!-- Helper hand-back, saved verbatim by the coordinator. -->

The report file was not written.** The harness refused my Write to `/home/user/graceful/src/attack2/referee_window_QQ/REPORT.md` (subagents must return findings as text), so the full report is below, ready to save there. My checker scripts are in that directory, and I deleted every `__pycache__`. The whole of `src/attack2/` is gitignored, so these files are untracked.

- **(E)** For every m ≥ 1 and 0 ≤ u ≤ m+1 there is a top block of k = 4m+2+2u legs at offset m. **No gap found.**
- **(R3)** For every m ≥ 1 there is a top block of k = 6m+3 legs. **No gap found.**

I took as given that `cpsum.solve(h,s)` solves CP(h,s), as you allowed.

## Family E, checked by hand

**CP parameters are right.**
- README §15 and `frame.cp_target` give the target [c−m, c+m] \ {c−u+1, c−u+3, …, c+u−1}, with c = n+1 and n = 2m+1−u.
- The report's {n+2−u, …, n+u} is the same set.
- `even.py` calls `cp_solve(m, u)`, so h = m and s = u, which is in range.

**BB frame.** The labels are [m+1, m+4t] with k = 2t, and X = [m+1, m+t] fills the bottom t labels.
- *Difference leg:* outer m+t+p, d = β(p), inner m+t+p−β(p) (relative p−β(p)).
- *Sum leg:* outer α(p), d = m+t+p, inner α(p)+m+t+p (relative p+α(p)).
- *Outers and d's:* α and β are bijections onto X, so each x ∈ X and each p ∈ P is an outer once and a d once. The d's equal the outers as multisets. Together with the label condition, this is equivalent to the definition.
- *Labels:* they are right if and only if P, D and S tile [1, 3t].
- *Inequality:* on a difference leg the inner is above m+t ≥ d; on a sum leg, inner = d + α(p) > d. The direction is difference < inner, as required.

**Mirror step.** With μ(r) = 3t+1−r and α(μ(p)) := β(p), α is a bijection because P is μ-invariant, and μ(p)+β(p) = μ(p−β(p)). So S = μ(D).

**Construction.**
- *Wing G:* g_i ↦ m+i has difference i, giving [1, u].
- *Wing G′:* (3t+1−m−2i) − (m+t+1−i) = t+u+1−i, giving [t+1, t+u].
- *Core:* P_mid = [t+u+1, 2t−u] has exactly n elements, and its differences are (2u−m−1) + i + σ(i).
  - Shifting the CP target by 2u−m−1 gives [u+1, t].
  - The comb is sent to m+2 … m+2u.
  - So the core differences are [u+1, t] \ G.

**Bookkeeping.**
- D = [1, t+u] \ G. This needs G ⊂ [u+1, t], i.e. m+2u ≤ t and m+2 ≥ u+1, both equivalent to u ≤ m+1.
- Then [1, t+u] = D ⊔ G, [t+u+1, 2t−u] = P_mid (n ≥ 1), and [2t−u+1, 3t] = μ(D) ⊔ μ(G).
- The three pieces of P are pairwise disjoint (μ(G) ⊂ [2t+1, 3t−u]) and P is μ-invariant.
- The images of β are [m+1, m+u], then [m+u+1, 3m+1], then [3m+2, m+t]. They tile X.

**Edge cases.**
- *u = 0:* G is empty and the differences are [1, t].
- *u = m+1:* n = m, G ⊂ [m+2, 3m+2], and CP(m, m+1) is solved by the identity.
- *m = 1:* covered by the general argument.

**Not tied to one σ.** The proof uses only the CP property of σ. To confirm this I ran family E with every CP(m,u) solution for m ≤ 4: 358 blocks, all valid.

## Family R3, checked by hand

- φ is a rotation of [−m, m]: c ↦ c+m+1 for c ≤ m, c ↦ c−m for c > m.
- i+φ(i) = 2c−m−1 on c ≤ m and 2c−3m−2 on c ≥ m+1. The two parity classes {1−m, …, m−1} and {−m, …, m} together give [−m, m].
- All legs are sum legs: K+i+2K+φ = 3K+i+φ, 2K+i+4K+φ = 6K+i+φ, 4K+i+K+φ = 5K+i+φ.
- *Outers:* K, 2K, 4K + [−m, m] = [m+1, 5m+2] ∪ [7m+4, 9m+4].
- *d's:* the same three bands, since φ is a permutation.
- *Inners:* 3K, 5K, 6K + [−m, m] = [5m+3, 7m+3] ∪ [9m+5, 13m+6].
- Outers and inners together are [m+1, 13m+6] = [m+1, m+2k].
- *Inequality:* inner = d + outer and outer ≥ m+1 > 0, so the difference is less than the inner.

## Code against the written text

I wrote family E and R3 again from the report's wording, in `referee.py` (`E_mine`, `R3_mine`). Their leg lists are identical to `even.E_legs` and `r3.R3_legs` in every case run. `fam.legs_from` uses α(p) = β(3t+1−p), which is the report's α(μ(p)) = β(p).

## What I ran

| Command (in `src/attack2/referee_window_QQ/`) | Result |
|---|---|
| `python3 referee.py 120 500` | **E:** 7500 blocks (all m ≤ 120, 0 ≤ u ≤ m+1), 0 failures, 0 differences from `even.py`. **R3:** m = 1..500, 0 failures, 0 differences from `r3.py`. |
| `python3 generic_sigma.py` | E with every CP(m,u) solution, m ≤ 4: 358 blocks, all valid. The negative controls (a missing leg; inner and outer swapped) are rejected. |

My checker `is_top_block` is written from the definition and does not use `core.check`. It checks the number of legs, that the labels are [m+1, m+2k], that inners ∪ d's are [m+1, m+2k], and that each difference is less than its inner. Each σ is also re-checked against the CP target before use.

## Wording corrections

1. **"d < u" should read "d < inner"** (both families). In `core.py` a leg is (u, v) with u the inner, but u is also family E's parameter, so the line can be misread. The inequality is proved in the right direction.
2. **"Ranges used: G ⊂ [u+1, t+u] needs m+2u ≤ t+u, that is u ≤ m+1" is wrong as written.** m+2u ≤ t+u reduces to m ≤ m+1+u, which always holds. What the bookkeeping D = [1, t+u] \ G needs is G ⊂ [u+1, t], i.e. m+2u ≤ t and m+2 ≥ u+1. Each is equivalent to u ≤ m+1. Fix the "Since G ⊂ [u+1, t+u]" line the same way.
3. **R3, "On the two runs of c it is a translation by ±" is garbled.** It should say: φ is a translation by +(m+1) on c ≤ m and by −m on c > m, and i+φ(i) runs over the two parity classes.
4. **R3, "each inner is at least the d plus the outer"** should say "each inner equals d + outer (all legs are sum legs), and outer ≥ m+1".
5. **E, "D := P−β" mixes coordinates** (relative p, absolute β(p)). Say once that this is the relative inner, because the absolute inner is m+t+p−β(p).

Files are in /home/user/graceful/src/attack2/referee_window_QQ:
- referee.py
- generic_sigma.py
- REPORT.md (not written; save the text above)
