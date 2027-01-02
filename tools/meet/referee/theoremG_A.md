# Referee A on Theorem G (0 on a named node, many piles), 2 January 2027 UTC

Attacked: [`zero_piles_linear.md`](../../../notes/zero_piles_linear.md) §§1 to 5 (and the short proof in §7), against [Theorem F](../../../notes/proofs/few_nonleaves_number_B.md). §6 (Theorem P′) was not read as referee. One AI reader.

## Verdict

**No gap found that needs a new idea, and no counterexample. The argument stands with the mends below, each a line or two.** §3, §4 and the five changes of §5 held up. §5 is written as differences from F, so what I checked is each difference against F's text; a reader B still has to write the whole in one file.

| item of the brief | result |
|---|---|
| 1. §3, sites next to the start | sound, with mend 1 |
| 2. §3, table of W, small trees round v | sound (also run exhaustively, below) |
| 3. §4 (c), parity count, and (d) | sound, with mends 2 and 3 |
| 4. §5 point 1, no upper bound for a pile | sound |
| 5. §5 point 3, ranges, suppliers, constants | mended (4, 5) |
| 6. §5 point 4, four remainders, conversions | sound |
| 7. the statement, by exact search | no counterexample |

## Mends

1. **§3: say how large m is.** "A place that y skips" allows S1 with y′ on low 2. If y′ is joined to w, that edge has deficit 2, the deficit of vt₁. *Mend:* take m a constant with 8 ≤ m ≤ 400 (so m > D, and the numbers m, m+p−i are far below 2¹⁰). Then an edge from y′ to a start node has a deficit m+g or a length m−g that no start edge has, and at most cancels one of y's provisional leaves.
2. **§4 (c), last clause** ("so each can be left with an even number"). Two helpers ≡ 1 with odd remainders A, B are not evened by reassigning existing conversions if neither has one to give. *Mend:* add two conversions that cancel (one lowers the remainder r to r−1 at A, one raises r−1 to r at B). The list of differences is unchanged and both flip.
3. **§4 (d): say that the blocks fit.** With one giant loose pile the block has p + 2W depths with p huge. It fits because the leaves are exactly as many as the unused entries, and the donors keep at least 10⁶r³ each, together far more than 4W. This is F §7.1's count again.
4. **§5 point 3: the inequality is too weak as printed.** F's Z = 10⁷(ν+2q+I+1) contains I = 8W = 8Bh, about 10⁴⁴ times h. "More than 10⁸(|U|+q+h)" does not give Z+1 units. *Mend:* "more than 10⁸(|U|+q+I)". It holds: h ≤ 400k ≤ 400q, Θ ≥ (C−K)q with C chosen after B, and in the second case δ after λ.
5. **§5 point 3: the odd node with z one larger** breaks "equality needs p ≡ p′ mod 480" for a supplier next to it: it now needs p′−p ≡ ±1. *Mend:* the suppliers' remainder also avoids the places of y, y′, s and the start **±1**.

Small: in §3 "at most 4 edges from v" should be 5 (node e of S5). S4 and S6 use "many piles" (with only two further non-leaf neighbours there are at most four piles); say so.

## What was tried against it

**§3.** For every table: places, deficits 0..D−1, D = l+p or h+p, and parity, by hand and then from the edges. An edge from y to the spare s can exist only when s is not in A, which is the S1 type (y high); its length is m−i, and no other fixed edge then has a short length, since y′ is low. So it does not collide. The free shift works when the moved node is y itself: y takes the next place of its end and pays the next deficit. The exchange in the {v,w,t₁} row is safe because otherwise the tree is D(a,b). The start node that is also a site is treated as loose; its pile goes through (d), or, if not a site, through (a).

**§4 (c).** Redone. Count of odd used numbers minus odd used lengths ≡ Σ over used nodes x on odd numbers of (1 + used degree). It is an identity about used entries, so it does not care where a conversion's input or output falls. (They never fall outside the free range: t ≥ 50h and |p| ≤ R.) With depth as the remainder, parity of number and of length is parity of depth on both sides L and H, as Q ≡ 0 mod 4. Nodes put back later stand on odd numbers only as leaves (p/4), which count 0.

**§4 (a), (d).** The four sizes in (a) are distinct forms in x for η ≠ 0, ±p. In (d), F's Hall argument does not care about d mod 4, and L_i → H_(i−d), H_(i−d) → L_i keeps inputs and outputs equal depth by depth.

**§5.** All places where F uses 100Λq: §4.2 (k large), §5.3 step 1 (−15·100Λq), §6.3 (−9Λq). G replaces the first two by ranks above 50 and the third goes. The count in case 2 of point 1 is right (at most 100 ≤ k₀ piles left out). Lemma 6 takes piles of any size. The imbalance that conversions repair comes only from loose edges and loose provisional leaves, is fixed before the random z, and is at most a constant times h. F's two grids are remainder 0 and remainders {1,2,3} taken together, so four grids change no constant in F §5.6.

## Programs ([`theoremG_check/`](theoremG_check/), `run.sh`, about six minutes, one thread)

All **Observation**. Written before and without opening `src/glue/piles_linear/`.

| program | what | result |
|---|---|---|
| `starts_A.py` | §3 as written, **every** admissible choice of w, t₁, t₂ and of the further nodes: all trees on ≤ 15 nodes with at least 5 piles, every v that is no leaf (48,923 pairs), and 40,000 random larger trees (687,618 pairs more); also every path Q up to 7 edges holding W, with the free shift | no failure; S1 to S6 all reached (S4 6 times, S6 22) |
| `near_dab.cpp`, `two_left.py` | exact search, v the middle node of D(a,b) with extra leaves, N ≤ 24 | below |

The programs do not test §§4 and 5.

## My own lead: how little is needed to rescue D(a,b)

v the middle of D(a,b), neighbours u, w. Add c ≤ 4 leaves at v; or at a new node below v or u; or at two new nodes (below v, below u, or one below each of u and w); or at the end of a path of 2 new nodes from v. Every a, b with N ≤ 24: 4,380 trees. **v carries 0 in all of them**, including c = 1 (two by a swap search, the rest by exact search). D(a,b) alone fails in 53 of 121 cases in the same range. **Observation.** So near the exceptions nothing suggests that the condition C·q is more than a price of the method; the exceptions look isolated. It does not touch the open cases of §7 (large sizes, giant piles).

## Sources

No paper opened or fetched. Folz's paper was not read; F was taken from our proof page, which is marked Proved. Nothing outside the repository was used.
