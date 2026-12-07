<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report BH on `src/attack2/explore/branchy/REPORT.md`

**Result: no mathematical gap in any statement I refereed.** I redid every proof step by hand. I also re-ran the computable claims with my own checker, written from the §0 definition:
- **Theorem S:** all 845 blocks are valid (`m ≤ 12`, `c ≤ 5`, every allowed `k`).
- **One broom, one chair:** brute-force least leaves equal B1 (`3m`) and C1 (`2m`, or `2m−1` for odd `m`) for every `m ≤ 6`.
- **Forks:** exhaustive least leaves equal F2 for all 15 cases with `m ≤ 2`, `k ≤ 5`. Four of these are gap cases, `(m,k) = (0,2), (0,3), (1,4), (1,5)`; each has a block with no leaves, as Conjecture F2′ predicts.

The fixes needed are wording only: Q1's parity step, summary item 1, F2's status line and the credit in Theorem L. B1 and C1 also need a few lines written out.

Checker files, in `/home/user/graceful/src/attack2/explore/referee_branchy_BH/`:
- `check.py`: the definition checker, Theorem S, broom and chair. It rejects corrupted blocks.
- `forks.cpp`: an exhaustive search. The smallest unassigned label is a leaf, a root or a child, so no case is counted twice.

## Verdicts

**Lemma G: NO GAP FOUND.** Labels and lengths split as `0…m | m+1…m+N`, and every root edge ends at label 0. The `m − f` variant is correct. The example's lengths are exactly `1…12`.

**Reduction: NO GAP FOUND.** Root edges and leaves have length equal to label. So the remaining lengths must equal the remaining labels as sets, and unused labels become leaves.

**Theorem Q: NO GAP FOUND.**
- `Σ over non-root edges of (upper − lower) = Σ label·(#smaller − #larger)`. Subtracting `Σ over non-root vertices of label` gives `Σ label·q = 0`.
- Each non-root edge adds `+1 − 1` to the charges, and each non-root vertex adds `−1`. So `Σq = −(N − r)`, and substituting `label = m + ρ` gives the identity.

**Q1: NO GAP FOUND; WORDING (parity).**
- **Charge patterns:** a child below its root has charge `−2`, a child above it `0`. So `(+2;−2,−2)`, `(0;−2,0)` and `(−2;0,0)` are correct.
- **Only roots carry +2:** correct; children carry 0 or −2, leaves 0.
- **Number of −2 entries:** each pattern has net `−2`, so there are `2P + (k−P) = k+P` of them.
- **g(P):** it is the rearrangement maximum. `g(P+1) − g(P) = 2(N−P) − 2(k+P+1) ≥ 2(a+1)` for `P ≤ k−1`.
- **Bound:** `g(k) = k² + 2ka − k`, and `2mk ≤ g(k)` is exactly `k + 2a ≥ 2m+1`.
- **Parity:** this is not a separate step, because `k + 2a` has the parity of `k`. Fix: "for even `k`, `k+2a` is even, so `≥ 2m+1` forces `≥ 2m+2`."
- **Simplification:** the two-case condition is equivalent to the single condition `k + 2a ≥ 2m+1`. Say so; it simplifies F2.

**Theorem S: NO GAP FOUND.**
1. **Star edges:** `p` is a permutation. For odd `k` it is a cyclic shift. For even `k` it sends `{0…j}` to the even numbers `2j, …, 0` and `{j+1…2j+1}` to the odd numbers `2j+1, …, 1`.
2. **Roots:** the sums `i + p(i)` are as claimed.
   - Odd `k`: `2i + j` for `i ≤ j` and `2i − j − 1` for `i > j`, which together give `[j, 3j]`.
   - Even `k`: `2j − i` and `4j + 3 − i`, which together give `[j, 2j] ∪ [2j+2, 3j+2]`.
3. **Roots above children:** lowest root minus highest child is `m + 2 − k + j`. That is `m+1−j` for odd `k` and `m−j` for even `k`, both `≥ 1` in the stated ranges.
4. **Leaf count:** the gap holds `m−j` cells (odd `k`), or `m−j−1` cells plus the one hole (even `k`). The top label is `m+N` in both parities. My code asserts the leaf count equals `a`.
5. **Root edges and leaves:** immediate.

**Theorem L: NO GAP FOUND in the translation.**
- The fork with root `x+y` and children `x, y` has edge lengths `y, x`.
- The Langford shift puts the triples on `[m+1, m+3k]` and the hooked hole at `m+3k`.
- Both worked examples check.
- Langford existence is quoted; I did not verify it.
- **WORDING (credit):** Skolem 1957 covers only perfect sequences with `d = 1`. Hooked Skolem sequences are O'Keefe 1961.

**Corollary F2: NO GAP FOUND, conditional on the quoted Simpson theorem.**
- **Coverage:** for each parity of `m`, the perfect and hooked residues together cover every `k (mod 4)`. The hooked condition `k(k−2m−1) + 2 ≥ 0` holds for every `k ≥ 2m+1`.
- **Boundaries:**
  - `k = 2m+1`: Theorem S with `j = m` gives `a = 0`.
  - `k = 2m+2`, `m` odd: `k ≡ 0 (mod 4)` is a perfect residue, and `k ≥ 2d−1 = 2m+1`, so it is covered.
  - `k = 2m+2`, `m` even: `k ≡ 2 (mod 4)` is a hooked residue. The hooked sequence covers `a ≥ 1`, and `a = 0` is in the stated gap.
  - Nothing else falls outside the gap.
- **WORDING (status):** "Proved, using Simpson 1983 (Classical; recalled from memory, citation not yet checked)".
- **WORDING (summary item 1):**
  - "one residue class" should be "two residue classes of `k` mod 4".
  - "stack on any graceful tree … iff" should be "form a block iff". The "only if" direction rules out blocks, not other graceful labellings of the glued tree.

**Theorem B1: NO GAP FOUND; slightly TOO COMPRESSED.** Write out two lines:
- Step 2: `ρ = x − s3` is impossible because `x ≤ s3`.
- Case `x = s2`: the pairing `s2 − s1 = s2` would give `s1 = 0`.

My own case split agrees with the report. It gives `(s1, 2s1, 3s1)` with `ρ = 4s1`, `(s1, 2s1, 4s1)` with `ρ = 6s1`, and `s3 = s1 + s2` with `ρ = 2s3`.

**Theorem C1: NO GAP FOUND; TOO COMPRESSED at "the other pairings".** Supply these lines:
- **(a)** `|ρ−x| = x` gives `ρ = 2x = 4y`, and `|ρ−z| = z` gives `ρ = 2z`, so `z = x`. The only option left is `ρ = x + z`.
- **(b)** `|ρ−x| = z` with `|ρ−z| = 2x` has no positive solution. Of the four sign choices, only `ρ = x − z`, `3x = 2z` survives, and it gives `ρ < 0`.
- **(c)** `|ρ−x| = y` with `|ρ−z| = x` forces `y = z`, `x = 0`, or a negative label. In the main branch `y = x − z` is impossible, which leaves `x = 2z`, `y = 3z`, `ρ = 4z`.
- **`m = 0`:** case (a)'s bound `3m+4` is not attained, since `z = 2 = x`. Case (c) gives top label 4, so the formula still holds.

## Minor (outside the brief)
§4 Literature says that at `m = 0` the fork blocks exist because diameter-4 trees are graceful. A graceful labelling need not put 0 at the hub, so that does not follow. My search finds blocks with 0 at the hub directly for `m = 0`, `k ≤ 5`; cite that instead.

An extra fork run up to `m = 3`, `k ≤ 9` was left running in the background (5-minute timeout); I did not read its output, and nothing above relies on it.
