# Referee A on page sixteen, lopsided junctions above one another (30 Dec 2026)

**Verdict: stands with a small repair** ([`LONG_ARMS_16.md`](../../../src/lobster/LONG_ARMS_16.md) §§1-4). No
counterexample. The repair is a missing count for the top node; the statement does not change.

## Repair

**§4 counts one branch only.** §1 allows three such branches at a [top node](../../../notes/proofs/top_junction_B_29dec.md),
but "K < 3·2^H + 2·2^H" and "400 e + 1500 gives μ ≥ 2^H (20 e + 75)" are one branch's figures (page eight's reader B
warns that they must not be carried over). With a top node the crude bound E ≤ K(2e + 1) is not enough for large e.
A count that works:

* blocks per branch at most b(h) = 4.5·2^h − 2 (worst lowest junction: S in two pieces, an end stretch B in three, u, R:
  b(1) = 7; then b(h) = 2 b(h−1) + 2), so K ≤ 13.5·2^H;
* a stretch cut in k pieces has colour differences adding to at most (2k − 1) e, a parent stretch at most e, a junction
  1, so E ≤ 15 e·2^H + 3·2^H;
* hence 8K + 2E + 20 ≤ 2^H (30 e + 114) + 20 ≤ 2^H (40 e + 150) ≤ μ, since the top node's condition 4 has 2^(H+1),
  giving μ ≥ 2^(H+1) (400 e + 1500)/20. ∎

**Two slips.** §3 "b_H ≤ 8^H · 4 S_max": the recursion gives about 4.2, say 5 (still far below ℓ₀). §3, "ℬ is closed":
the two shifts differ by about S, so R ∪ mirror is everything only up to holes of that order; they do not pile up,
because the base's intervals are only shifted and extended and the shifts differ by at most σ* in all.

## What was checked (the brief's points)

1. **Stacks.** Direction of every moved free end: an edge whose boundary is at or above the top of the root's block
   moves up, one below it moves down. S's edge takes the boundary above R and afterwards only moves up in inside rows,
   by at most σ* − σ; in page-eight joins it moves by a parent stretch. Three-piece second edges move down and §2.1's
   range covers it.
2. **Inside row** with an end stretch or a lopsided big side: right. An end stretch there must not use the high
   two-piece shape; the page says so.
3. **Upside down:** the old edges keep their boundaries, the three new ones get one each; (a)-(d) and the join above hold.
4. **ℬ, condition 4, counts:** right for one branch; top node as above. The top node's "good t" estimate holds with
   β ≤ 0.05 ℓ₀.
5. **Own programs**, below. 6. **Rough to real:** page fifteen §3 does carry over; only the count above was missing.

## Own programs ([`long_arms_16_A/`](long_arms_16_A/), `run.sh`)

No program of the page is imported. The data model, checker, page-eight join and inside row are page fifteen's referee's
(`ref15.py`); the new rows are written from the text. Each row is used twice: as exact interval sets (to measure the
loss) and as a construction checked from the definition (halfway, margins, (a)-(d), room).

| run | result |
|---|---|
| stacks of up to 5 levels, balanced big sides of height up to 6; S at 100·8^H W exactly and 10⁶ times that; steps 8 and 10⁴; Y/X 1/2.9 and 1 | every sampled place of the sets built; lost at most 7 (σ* + W) |
| unlike stacks under one junction, big/small 2.899; eight levels | every sampled place built; lost at most 5 (σ* + W) |
| controls: equal small sizes; sizes growing upward | many places fail, as required |
| whole tree: upside-down row, then a junction above it | 258,880 nodes, exact α-labelling tested from the definition |
| whole tree: upside down over two stacks (S, ((S₁,(X,Y)), (S₂,(X,Y)))) | 344,331 nodes, exact α-labelling |
| controls: colour counts ignored; one free end's place moved by one | both wrong, as required |

**Limits.** The whole trees keep none of conditions 1, 2 (only in part) and 4 (margin 15). No whole tree with a top node
and lopsided branches, and none at the theorem's sizes. Pieces are labelled by page eight reader B's `oracle.cpp`, which
only proposes. Statement D not rerun.

## Own lead (measured, `lead.py`)

Condition 3's **eighth can be a half**: with each small stretch 2, 3 or 4 times shorter than the one below, 532 of 532
places built at each; at 1.5, 1.25 and 1.1 about 57 % (301 to 308 of 532). The arithmetic agrees: the moves on S's edge add to
less than S when the sizes halve. §3's "under S/4" and σ* ≤ 8/7 would change; the bound b_H would use σ* ≤ 2 S_max.
