<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Solved, but not refereed. P(k) now has an explicit block table for every k ≡ 10 (mod 12) with k ≥ 46.** One design covers every k ≡ 2 (mod 4) whatever k is mod 3: k ≡ 6 (mod 8) for k ≥ 38, and k ≡ 2 (mod 8) for k ≥ 58. The design is affine in v, and no mod-3 condition appears. The hand check below is the coverage argument; it has not been refereed. The ranges checked by computer are an **Observation**. If the argument holds, the README's last open case for stems of length 4 is closed, because the stored cores cover k ≤ 40. That would make S(J,4,M), M ≥ 2, true for every J ≥ 3. This needs referees before it goes in the README. No literature search was done.

### The design ("three crossings")
k ≡ 2 (mod 4). Let u = (k+2)/4, N = 3u, m = k/2.

**Lower half.** Every lower hub goes straight across to its mirror leaf, except for one hub that goes up.
- Every lower hub k+a goes to leaf k−a, for a ∈ [1, k−2] with a ≠ k/2+3. The lengths are the even numbers 2..2k−4 except k+6.
- Hub 2k+1 comes down twice: to leaf 1 (length 2k) and to leaf k/2−3 (length 3k/2+4).
- Lower hub p = 3k/2+3 goes up to leaf 7k/2+1 (length 2k−2).

This satisfies the forced hub-sum identity (pk/REPORT.md). The pk3 obstruction does not apply, because that design had only one crossing.

**Upper half,** in mirrored coordinates: upper hub 3k+1−i, upper leaf 3k+1+j, length i+j. "i: d" means j = i+d, which is the same as c = 6k+2+d.
- The top block [N+1, k−2] with d = +1 is forced, because these are the largest odd sums.
- Hub p's leaf j = k/2 is forced, because 2k−2 can only come from p.
- What remains is **R(u)**: hubs [1, N]; leaves {0} ∪ [2, N+1] minus {m}; sums {1} ∪ the odd numbers in [5, 2N−1] ∪ {k+6}.

**Table, u even** (u = 2v, k = 8v−2, N = 6v, v ≥ 5):

| i | d |
|---|---|
| 1 | −1 |
| [2, v] | 1 |
| [v+1, 2v−2] | 3 |
| 2v−1 | 2v+1 |
| 2v | 3 |
| 2v+1 | 1−2v |
| [2v+2, 3v−3] | 3 |
| 3v−2 | 2v+3 |
| 3v−1 | 3−2v |
| 3v | 1 |
| 3v+1 | 2v+1 |
| 3v+2 | 1−2v |
| [3v+3, 4v−1] | −1 |
| 4v | 1 |
| 4v+1 | 1−2v |
| 4v+2 | 2v−1 |
| [4v+3, 5v+1] | −1 |
| [5v+2, 6v−1] | 1 |
| 6v | 4−4v (the even sum k+6 = 8v+4) |
| [6v+1, 8v−4] | 1 |

**Table, u odd** (u = 2v+1, k = 8v+2, N = 6v+3, v ≥ 7):

| i | d |
|---|---|
| 1 | −1 |
| [2, v] | 1 |
| [v+1, v+2] | 2v−3 |
| [v+3, 2v−1] | −1 |
| 2v | 2v−1 |
| 2v+1 | 1−2v |
| 2v+2 | 2v+3 |
| [2v+3, 3v−1] | −3 |
| [3v, 3v+2] | 1 |
| 3v+3 | 2v+3 |
| [3v+4, 4v−4] | 1 |
| 4v−3 | 3 |
| 4v−2 | 1−2v |
| [4v−1, 4v+1] | 3 |
| 4v+2 | 4 (the even sum k+6 = 8v+8) |
| [4v+3, 5v−3] | 5 |
| 5v−2 | −2v−1 |
| 5v−1 | 1−2v |
| [5v, 5v+2] | 3 |
| 5v+3 | 1−2v |
| [5v+4, 6v+1] | 3 |
| 6v+2 | 5−2v |
| 6v+3 | −2v−5 |
| [6v+4, 8v] | 1 |

### Coverage argument (written, not refereed)
I listed each row's leaves j = i+d and sums 2i+d (or i+j for single hubs) and checked them in i-order.

- **u even, leaves.** In order, the rows give 0, 2, [3, v+1], v+2, v+3, [v+4, 2v+1], 2v+2, 2v+3, 2v+4, [2v+5, 3v], 3v+1, [3v+2, 4v−2], 4v, 4v+1, [4v+2, 5v], 5v+1, 5v+2, [5v+3, 6v], 6v+1. That is exactly {0} ∪ [2, 6v+1] minus {4v−1 = m}.
- **u even, sums.** They are 1, the odd numbers [5, 2v+1], 2v+3, [2v+5, 4v−1], 4v+1, 4v+3, 4v+5, [4v+7, 6v−3], 6v−1, 6v+1, 6v+3, [6v+5, 8v−3], 8v−1, 8v+1, 8v+3, [8v+5, 10v+1], 10v+3, [10v+5, 12v−1], and the even sum 8v+4.
- **u odd.** The same listing gives the leaves {0} ∪ [2, 6v+4] minus {4v+1}, and the sums 1, the odd numbers [5, 12v+5], and 8v+8. The rows interleave single sums such as 4v−1, 4v+1, 6v−3..6v+7 and 8v−5..8v+9 between the stretches.
- **Hubs.** In both tables the hubs are [1, N] in order.
- **Valid range.** The intervals are correctly ordered once v ≥ 5 (u even) and v ≥ 7 (u odd).
- **Gluing to P(k).**
  - Odd lengths: the lower half gives 3k/2+4. R gives 1 and 5..3k/2+2. The top block gives 3k/2+6..2k−3. Together that is every odd length except 3 and 2k−1.
  - Even lengths: the lower diagonal gives 2..2k−4 except k+6, R gives k+6, p gives 2k−2, and 2k+1 gives 2k.
  - Leaves: the lower leaves are [1, k−1]. The upper j are {0} ∪ [2, k−1].
  - Hubs: [k+1, 2k−2], 2k+1 twice, and [2k+3, 3k].
- **Why the computer range closes the argument.** Every end point has the form a·v + b with |b| ≤ 11. Past a small threshold, the order of end points is fixed and each covering condition is an affine identity in v. So checking two values of v of each parity beyond the threshold proves every v. The exact checks below cover every v in the range.

### Verified (Observation)
- `python3 -B pk4.py 6 3000` and `pk4.py 3001 12000` check every k in the classes with k ≤ 12000 against `resP.data`: hubs with multiplicity, leaves, and lengths each once. That is 2989 values of k, 997 of them with k ≡ 10 (mod 12). There were no failures.
- `verify_pk4.py` sends each pairing through `construct.core(2k, P)`, then `treecheck.hyp` and `treecheck.tree`, then the independent definition check in pk2's `verify_pk2.tree_ok`. That check covers the labels, the lengths, the S(J,4,M) shape with centre 0, M leaves per hub, connectivity, and strict decrease along every path from 0. There were no failures in 578 trees:

| k in the classes | M | trees |
|---|---|---|
| every k in [38, 402] | 2, 3, 4, 6, 9 | 450 |
| every k in [1002, 1202] | 2, 5 | 102 |
| every k in [2902, 3002] | 2 | 26 |

- Negative control: 167 random leaf swaps, all rejected.
- `symtab.py` confirms that the symbolic tables above are what `pk4.py` produces, at v = 40, 41 and 100.

### How it was found
1. `lowscan.py` / `scan1.py` searched lower halves with one lower hub up and two upper hubs down, under the sum identity. Only the all-diagonal lower half (e1 = e2 = 0) left a feasible remainder for k = 46, 58, 70.
2. With that lower half, the upper remainder is almost all odd sums. The top block and p's leaf are forced, which leaves R(u). This reduction works for every k ≡ 2 (mod 4).
3. I first tried windows at 0, u, 2u, 3u, sharing window contents across several u and with a constant d on each stretch between windows (`joint.py`). CP-SAT proved this **infeasible** at window half-width 6 and 10. This is the same kind of failure as pk3: windows at multiples of u give only coincidences.
4. Windows at multiples of v ≈ u/2 work (`jv.py`). One joint CP-SAT model over three sample values of v gives one table per parity of u. For u odd, the top window is anchored at N.

### Dead ends
- The window design at multiples of u is infeasible, as above.
- The breakpoint-minimal single-k solutions of R (`rr.py`) are staircases such as d = 1, 3, 5, 3 with single exceptions. Their end points satisfy three affine equations in one parameter, so they hold only at isolated u (for example u = 21).
- Other lower halves were infeasible at k ≥ 58, in particular the pk2-like ones with a second diagonal b = a+1.
- Lowering the bound failed: for u odd, half-width 2 is infeasible, and adding small v to the samples is infeasible.
- Outside the classes, the formulas fail at k = 6, 10, …, 34, 42 and 50. These k are covered by Family II or the stored cores anyway.

### Files
Everything is in `/home/user/graceful/src/attack2/explore/pk4/`. Nothing outside it was touched, nothing was committed, and every file is under 7 KB.
- `/home/user/graceful/src/attack2/explore/pk4/pk4.py`: the tables, with `table(k)`, `classes(k)`, `pairs(k)` and `check(k, P)`, in the same interface as pk2. Usage: `python3 -B pk4.py KLO KHI`.
- `/home/user/graceful/src/attack2/explore/pk4/verify_pk4.py`: the construct, tree and negative-control checks. Usage: `python3 -B verify_pk4.py KLO KHI STEP M…`.
- `/home/user/graceful/src/attack2/explore/pk4/symtab.py`: prints the symbolic tables.
- `/home/user/graceful/src/attack2/explore/pk4/jv.py`: the joint window search. `des2_r0.json` and `des3_r1.json` are its raw output.
- Exploration scripts: `lowscan.py`, `scan1.py`, `rem.py`, `up.py`, `bp.py`, `rr.py`, `joint.py`, `joint2.py`.

I ran over the 45-minute time box by a little.
