# Second reader B: `paper/cordial/section4_gadget.md` (30 Dec 2026)

**Verdict: passes with repairs.** The mathematics stands, constants included, for sums and differences; all repairs are
wording or fitting it into [`draft.md`](../../../paper/cordial/draft.md). The check below was written before
[referee A](section4_gadget_A.md) was opened.

## Attacked by hand
* |X| ≤ 2b, degrees in X ≤ 5b, not deep ≤ 12b, bottom deep ≥ 3i/20. Greedy gives at least 3i/100, which exceeds
  ⌈i/40⌉ + ⌈i/250⌉. The blocks are disjoint, every free node has degree 2 and no leaf, H is a tree.
* (Φ) is what the counts require; w₀ has coefficient 1 for both kinds; probability ≥ 1/k³. Chernoff for w/50 and for 12;
  variances 3w + 6 and w + 2; Bernstein with Δ = √(7wL); means give |A − q/k|, |B − 2q/k| ≤ Δ + 1.
* Gadget: the four values; Θ moves by 4h (differences), 0 (sums). O, D, D′, s₀ ∈ 2A, Hall, the k + 2 gadgets (s₀ = 0
  included), the last gadget (τ → 0 in both cases). 4k/9 < k; 12 per pattern; moves at most 60 and 20.
* s ≥ q/k − Δ − 61 > 0; excesses 2Δ + 122 and 1.5Δ + 72; 3.5Δ + 196 ≤ w/50; leftover patterns sum to −τ = 0.
* W = ⌈4·10⁵L⌉ suffices for §4, and §§3 and 5 never use the g term.
* [Figure](../../../figures/constant_B_gadget.png): the numbers and all eight lengths are right.

## Repairs
1. **Clash:** A, B are the new counts, but A is the group ("a₁, …, a_k be A", "2A", "p_i of A"). Call the counts N, M as
   in §3.
2. **Clash:** w is i/k and also an end of the gadget path (next to w₀). Rename the ends v, v′.
3. State why the greedy choice succeeds: at most 5 bottom deep nodes lie within distance 4 of a chosen one, itself
   included.
4. Say that ν counts nodes of T (a node of H two or three times); otherwise ΣA = q is not right.
5. "Number the free leaves in blocks by Hall": blocks cut by EGZ first.
6. On swapping in: draft.md now says k² (ln k)² for general groups (abstract, author's box, line under Sizes), and defines
   W with the g term; with this section it is k² ln k for every A, so those go back. Also the box's "§4, steps 3 and 4",
   the editor's note on the gadget version, the unused "g < 0.37L" in §2, and a figure number (it replaces Figure 4).

## Program ([`work_section4B/`](work_section4B/), `sh run.sh`, about 10 minutes, at most 4 processes)
The whole section on whole trees, every node and value count recounted from the definition; no outside code.
* **64 of 64** runs right (six tree families, sums and differences, groups up to 30 elements, up to 16 million nodes).
  The 24 runs with k = 2, 3 are at the theorem's own size; the others are at 0.2, 0.1 or 0.03 of it.
  Differences for non-cyclic groups were run too, beyond the claim.
* Also asserted: the counting bounds, at most 5 excluded per choice, Θ, parity, τ, moves, excess, K ≤ w/50.
* The leaf conditions are waited for; w₀'s number is solved for, asserting exactly one solution.
* Controls, runs failed out of 8: no leaf condition 8, 8; no (Φ) 8, 8; no parity gadgets 8 (Z₅); no Hall order 6, 8;
  no gadget with −e 8, 7; no last gadget 5, 6, 6. Below 8 is where τ or s₀ happened to vanish. Without the parity
  gadgets Z₂³ sums fails 0 of 8, as it should: there s₀ = 0 always and they are not needed.

**Not checked:** the probability bounds are not measured; no run for k ≥ 4 at the full size.

## After the swap into `draft.md` (30 Dec 2026, commit 0dc38b8)

**Does not fit, in one place (wording):** the line "Sizes for small k" gives K with `576gk ln(16gk²)`, but the sentence
that defined g (A = Z_{d₁} × … × Z_{d_g}) was removed, so g is undefined. Fix: "where g is the number of cyclic factors
of A" (g = 1 in the table).

Everything else fits. All six repairs are in; §§2, 3 and 5 agree with the new §4 (§3 needs only w ≥ 4·10⁵L); the order
k² ln k holds for every group; all ten table entries recompute; the other finish is smaller for every cyclic k from 2 to
1358 and not from 1359 on (computed to 200,000).
