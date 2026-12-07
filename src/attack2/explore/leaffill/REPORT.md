# Leaves as filler: each leaf counts as two legs (`src/attack2/explore/leaffill/`)

## What was found

**Theorem F (status: awaiting referees).** Let `m ≥ 1`, `a ≥ 0`, `b ≥ 1`. There is a top block at offset `m`
made of `a` leaves and `b` legs of length 2 (all hung at the centre `0`) **if and only if**

    2a + b ≥ 2m + 1   (b odd),        2a + b ≥ 2m + 2   (b even).

**Corollary.** If a tree `T` with `m` edges has a graceful labelling with `0` at the vertex `v`, then `T` plus `a`
leaves and `b` legs of length 2, all at `v`, is graceful whenever the inequality holds. With `a = 0` this is
Corollary 15.5 (`b ≥ 2m+1`); with `b = 1` it says *one* leg of length 2 can be added at the cost of `m` leaves.

Why it matters: the coin bound `b ≥ 2m+1` for legs alone is not the end of the story. Leaves trade against legs
at the fixed rate one leaf = two legs, and the trade is exact.

## Definitions

A *top block at offset `m`* with `N` edges is a set of legs hung at `0` whose labels are exactly
`m+1 … m+N`, whose edge lengths are exactly `m+1 … m+N`, and whose lengths strictly decrease outward along each
leg (README §15). Here `N = a + 2b`.

* A leaf at label `x` is the edge `0–x`; its length is `x`.
* A leg `(f, s)` is the path `0–f–s`; its lengths are `f` and `|f − s|`, and it needs `|f − s| < f`.

So every first label is also a length, and the block condition reduces to:

> (*) the `b` differences `|f − s|` are exactly the `b` second labels `s`.

Leaves play no part in (*): they only fill the cells of `[m+1, m+N]` not used by legs.

## Proof of "only if"

Let `S` be the set of second labels and `D` the multiset of differences; by (*) `ΣD = ΣS`.

1. The `2b` leg labels lie in `[m+1, m+N]`. For any perfect matching of `2b` distinct numbers, the sum of the
   differences is at most (sum of the largest `b`) − (sum of the smallest `b`).
2. The largest `b` leg labels sum to at most `b(m+N) − b(b−1)/2`. The smallest `b` sum to at least
   `b(m+1) + b(b−1)/2 =: B`. Also `ΣS ≥ B`, since `S` is a set of `b` leg labels.
3. So `B ≤ ΣS = ΣD ≤ b(m+N) − b(b−1)/2 − B`, i.e. `2B ≤ b(m+N) − b(b−1)/2`.
4. Divide by `b` and put `N = a + 2b`: `2m + 2 + (b−1) ≤ m + a + 2b − (b−1)/2`, i.e. `a ≥ m − (b−1)/2`,
   i.e. `2a + b ≥ 2m + 1`. For even `b` the left side is even, so `2a + b ≥ 2m + 2`.

## Proof of "if"

**Step 0 (more leaves are free).** If a block exists for `(m, a, b)`, one exists for `(m, a+1, b)`: add the leaf
at the new top label `m+N+1`. Its length `m+N+1` is new. So it is enough to build the least `a` for each `b`.

**Step 1 (`b ≥ 2m+1`, `a = 0`).** README Theorem 15.1 (Proved): a top block of `b` legs of length 2 exists at
offset `m` for every `b ≥ 2m+1`.

**Step 2 (`b = 2j+1 ≤ 2m−1`, `a = m − j`).** Take a permutation `p` of `{0, …, 2j}` whose sums `i + p(i)` are
exactly `[j, 3j]` (for `j = 0` the identity; for `j ≥ 1` this is `CP(j, 0)`, README §15 "the whole band",
Proved, shifted from `1..n` to `0..n−1`; any solution will do).
Legs: `(f_i, s_i) = (2m+2 + i + p(i), m+1+i)` for `i = 0 … 2j`.

* Second labels: `S = [m+1, m+2j+1]`.
* Differences: `f_i − s_i = m+1 + p(i)`, which run over `[m+1, m+2j+1] = S`. So (*) holds.
* First labels: `F = [2m+2+j, 2m+2+3j]`, an interval of `2j+1` values. `F` lies above `S` because `j ≤ m − 1`
  gives `2m+2+j > m+2j+1`.
* Order: `f_i − s_i < f_i` since `s_i > 0`.
* Leaves: the cells between, `[m+2j+2, 2m+1+j]`; there are `m − j` of them.
* Top label: `2m+2+3j = m + (m−j) + 2(2j+1) = m + N`. Every cell of `[m+1, m+N]` is used once.

**Step 3 (`b = 2j+2 ≤ 2m`, `a = m − j`).** Take a permutation `p` of `{0, …, 2j+1}` whose sums are exactly
`[j, 3j+2] ∖ {2j+1}` (this is `CP(j+1, 1)`: band `[c−h, c+h]` minus the comb `{c}`, with `h = j+1`, `n = 2j+2`,
`c = n+1`, shifted to `0..n−1`; covered by the same Proved theorem, which needs `h ≥ 1`, `0 ≤ s ≤ h+1`).
Legs as before: `(2m+2 + i + p(i), m+1+i)` for `i = 0 … 2j+1`.

* `S = [m+1, m+2j+2]`; differences `m+1+p(i)` run over `S`.
* `F = [2m+2+j, 2m+4+3j] ∖ {2m+3+2j}`. `F` lies above `S` because `j ≤ m−1` gives `2m+2+j > m+2j+2`.
* Leaves: `[m+2j+3, 2m+1+j]` (`m − j − 1` cells) and the hole `2m+3+2j`: `m − j` leaves.
* Top label: `2m+4+3j = m + (m−j) + 2(2j+2) = m+N`.

Steps 0 to 3 cover every `(a, b)` allowed by the inequality: for `b ≤ 2m`, the least `a` is
`m − ⌊(b−1)/2⌋ = m − j`; for `b ≥ 2m+1` it is `0`. ∎

## Examples (offset 3)

* `b = 3, a = 2`: legs `(9,4), (11,5), (10,6)`, leaves `7, 8`. Differences `5, 6, 4`.
* `b = 2, a = 3`: legs `(8,4), (10,5)`, leaves `6, 7, 9`. Differences `4, 5`.
* `b = 1, a = 3`: leg `(8,4)`, leaves `5, 6, 7`. One leg, whose first label is twice its second.

## Checks

* `trade_check.py 4`: brute force from the definition for `m ≤ 4`, `b ≤ 2m+3`, `a ≤ m+2`: existence agrees with
  the inequality in every case (0 disagreements).
* `build.py 9`: the Step 2 and Step 3 blocks (permutation found by search, not by the explicit CP rule) built and
  checked from the definition for `m ≤ 9`, least `a` and two more: 297 blocks.

## Not done

* Literature not searched. Nearest known to us: Dumitru–Nacu 2026 (spiders: fixed legs plus many unit legs).
  Not claimed new.
* Legs of length 3 with leaf filler; filler by other small pieces.

## After two referees (BA, BB, 7 Dec): no gap found by either

1. Explicit permutations, so no search is needed. Step 2 (`n = 2j+1`): `p(i) = (j+i) mod (2j+1)`. Step 3 (`n = 2j+2`): `p(i) = 2j − 2i` for `i ≤ j`, `p(i) = 4j+3 − 2i` for `i > j`. Own check `j ≤ 199`.
2. The block condition is (*) together with `|f − s| < f`.
3. The Corollary needs `m ≥ 1`, `b ≥ 1`, as the theorem does.
4. Referee checks: BA brute force `m ≤ 6` (425 cases) and, without using (*), `m ≤ 5`; 44,508 blocks built for `m ≤ 120`. BB brute force `m ≤ 4`; 1,260 blocks for `m ≤ 20`.

**Status: Theorem F is Proved; entered in README §15.**
