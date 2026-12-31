# Referee C on the linking-hub step (distinct_B_31dec.md, commit c027cd87; §§2, 3, 6), 31 Dec 2026

## Verdict: small repairs (wording only). The linking-hub step holds; Theorem 2 with c = 1/91 stands as far as §§2, 3, 6 go

## Repair

§2, "High hubs": "and for Theorem 2 also **all common ancestors** of strong hubs". Read literally this adds every node of S
above a strong hub, and then |H| ≤ 2n/k* is false (a long path of hubs above two strong ones). Write **"the lowest common
ancestor of every two strong hubs"**. That set is closed, lies in S (S was closed first) and has at most twice as many members as there are strong hubs,
which are at most n/k*. The Words table ("common ancestor of strong ones") should read the same way.

## The step, attacked

| point | outcome |
|---|---|
| A linking hub's number is "free" | Yes: hub numbers are distinct and only strong hubs have strips. (★) is about y = ℓ(s) for strong s only; π never involves a linking ℓ |
| Linking number lies in [0, Z_H), not [Z_H, Z) | Lengths to tops are at least Z − Z_H ≥ Z_H, so they are dealt. (F1), (F3), (F4) hold for every free y; (F1)'s q²Z_H term is harmless |
| n_H, q_H, strips | n_H = Σk_s over strong hubs = the round H tops; linking tops are counted in n_0, so in q_0 and in Σq_j + q_H + 2ρ ≤ 1 |
| Round 0, κ | Linking and low hubs have fewer than k* pieces, so κ ≤ k*/m + C(√(k*L/m) + L) ≤ Ck*/m, as k*/m = n^(43.54c) |
| Round 0, exponent of (k*/(mq²B))^(1/3) | −10.107c against −10.06c: holds, with the same k* bound as for low hubs, so linking tops change nothing |
| Round 0, loads and R(d) | Uniform blocks, each with probability 1/m; the parent's kind is not used |
| Two nodes with equal y in round 0 are siblings (used for P = 2κ) | Yes: distinct hub numbers |
| Low hubs: at most one high hub just below | Linking hubs are in H, and H is closed, so still true |
| Strong strips | Every k_s ≥ k*: length at least n^(43.54c) > Z_H ≤ 12n^(42.4c); places minus tops θk_s/m − O(Z_H) > 0 with 0.14c to spare; strips fit in a block |
| Round H thin (strong hubs exist, n_H < n^(1−6.04c)) | q_H = 0, its tops are special, u_H = 0 trivially. Round 0 is unaffected |
| Linking hub with no piece | No strip, no top; only its number and its hub edges, handled as for any high hub |
| Reserve supply at a strong y or y′ | At most one of the two lengths can satisfy x = π(length); mean at least ρ³(B − CZ_H − 1) stands |
| §6 (i), (3) | Depth 0 (rounds H and 0) uses uniform blocks only; no step depends on which hub is the parent |

No other gap found in §§2, 3, 6. §4, §5 (beyond the lines these use) and the matching lemma's proof were not re-refereed.

## Own checks

A script of mine (not kept): 3,000 random trees — pieces at most h, one tail, closure and |H| ≤ 2·(strong), at most one high
hub below a low one, linking hubs below k* (726 trees have linking hubs, 279 of them one with no piece). 600 random unequal
strip patterns: π one-to-one, at most 1 linked length per free number and sign (control, strong numbers: up to 1146).
Exponents in exact fractions. None of this tests the asymptotic estimates.
