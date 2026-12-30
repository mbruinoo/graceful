# A tip on every end stretch (reader B, one file)

**Result.** In the three theorems of [README §43.10](../../README.md#4310-balanced-junctions-to-any-depth), and at the top
node over them, **every end stretch may end in a tip**: an arbitrary tree with an
[α-labelling](../../GLOSSARY.md#alpha-labelling), joined by a suitable node to the far end of the stretch and having up to
9/10 as many nodes as the stretch. The whole tree still has an α-labelling, so it is graceful.

**Reader B's check: passed** (30 Dec 2026; §6). Computer-assisted through Statement D only. **Status: Proved** (helm, 30 Dec
2026; README §43.11). First writer: [`GUESTS.md`](../../src/lobster/GUESTS.md) "Third part"; referee A:
[`guests_tips_A.md`](../../tools/meet/referee/guests_tips_A.md) (stands with a small repair, carried here in §2).

![the four orders of the blocks, and one real tree of 18 nodes stacked in order III beside its linear diagram](../../figures/tips_B.png)

In the picture the tree is far below the theorem's sizes; it shows the order of the pieces only. Its labelling is found
and checked by [`tips_B.py`](../../src/figs/tips_B.py).

## 0. Words and inputs

| handle | plain meaning | small example |
|---|---|---|
| stretch, letter | a lobster written along its spine: 0 bare spine node, 1 with a leaf, 2 with a leg of 2 nodes, 3 with a node carrying two leaves; letter x has x + 1 nodes | 3 1 0: 7 nodes |
| F, f | an end stretch without its tip, f nodes | the picture: p0, p1, p2 together, 15 nodes |
| tip G, u, g | a tree hung on the last spine node of F by its node u; g nodes | the red star |
| π | the place of u in G's α-labelling, or its depth, whichever is smaller | the picture: u is on number 8 |
| colour, place, depth | two colours, every edge joins two different ones; places 0, 1, 2, … on each colour from the bottom; depth = (nodes of the colour) − 1 − place | |
| composite | F with its tip, s = f + g nodes | |
| p0, p1, p2 | F cut between letters into at most three parts, in order from the root end | blue, orange, green |
| block, line, boundary | the pieces side by side, each as long as it has nodes (a junction: 0); where neighbours meet | the bars |
| rough labelling | a line with one cut edge for each boundary, the boundary exactly halfway between the edge's two points | |
| pinned, free end | an end of a piece meant for the bottom or top rim of its block, or for a point inside | B, T, F below |
| root on top at t; root free at x | the root is at the top of its block, at position t / on no edge, at position x | the red mark |
| m, μ | m(branch) = μ + the parent stretches above it; μ is the least margin | |
| (a)–(d) | (a) every cut edge over the boundary just above the root's block has a free end; (b) an edge with two pinned ends joins two neighbouring blocks; (c) no piece has two free ends, two pinned ends are at opposite rims (the root counts as pinned); (d) free points at least m from both rims, pieces at least μ long | |

**Inputs.** Statement D (README §43.4, Proved, computer-assisted). Kotzig 1973, Lemma 5 (the joining rule, Classical).
The rough rule, the cuts and the end places of [8B] = [`long_arms_8_B_29dec.md`](long_arms_8_B_29dec.md) §§2-3 and 7, of
[12B] = [`long_arms_12_B_29dec.md`](long_arms_12_B_29dec.md) and of [top] =
[`top_junction_B_29dec.md`](top_junction_B_29dec.md). Those pages are not repeated; §§2-4 say exactly what changes in them.

## 1. Theorem

**The tips.** Let d ≥ 0. A *tip* of an end stretch of f nodes is a tree G, joined by an edge from its node u to the last
spine node of the stretch, such that (i) G has an α-labelling with π ≤ 4; (ii) its two colours differ in number by at
most d; (iii) G has at most 9f/10 nodes. G need not be a lobster, and its nodes may have any number of edges.

**Theorem.** Take any tree covered by the first, second or third theorem of §43.10, or by the top-node theorem, except
that each end stretch may also carry a tip. Read the conditions as follows:

* "nodes of a branch" counts the tips; "an end stretch of ℓ nodes" counts the stretch **without** its tip;
* conditions on letters and colours are asked of the stretches only;
* every parent stretch has at least 2^H (480e + 40d + 1600) nodes; with the top node, every parent stretch and the number
  w have at least 2^(H+1) (800e + 60d + 2500);
* everything else is unchanged.

Then the tree has an α-labelling.

## 2. The one lemma: a composite can do all an end stretch does

[8B], [12B] and [top] use an end stretch only through the places where its root can be on top and where a free root can be,
together with (a)–(d), the number of its blocks and their colour differences. An end stretch of s nodes with margin m
offers root on top at every t in [m, s − m] (at most: [12B] §2) and at t = s, and root free at every x in [m, s − m].

**Lemma.** If f ≥ 12m and g ≤ f − 6m, the composite (s = f + g) has rough labellings with (a)–(d) and root on top at every
t in [m, s − m] and at t = s, and with root free at every x in [m, s − m].

*Proof.* B = pinned on the bottom rim, T = on the top rim, F = free. Blocks from the bottom of the line. F's first piece
p0 holds the root on its top. A piece's *first* end is toward the root.

| row | blocks | sizes | p0 first, last | p1 first, last | p2 first, last | u on | root at | t or x in |
|---|---|---|---|---|---|---|---|---|
| I | p0 p1 G | p0 = t, p1 = f − t | T, B | F, T | | G's bottom | t | [m, (f−m)/2] |
| II | p0 p1 p2 G | p0 = t, p1 = m, p2 = f − t − m | T, F | T, B | F, T | G's bottom | t | [2m, f − 3m] |
| III | G p2 p0 p1 | p0 = m, p2 = c, p1 = f − m − c | T, B | F, B | F, B | G's top | g + c + m | [g + 3m, g + f − 2m] |
| IV | p2 G p0 p1 | p1 = r, m ≤ r ≤ 2m, p0 = a = max(g + m, r + m), p2 = f − r − a | T, F | T, B | F, T | G's bottom | g + f − r | [g + f − 2m, g + f − m] |
| top | G p0 | p0 = f | T, B | | | G's top | s | s |
| free, G above | p0 G | p0 = f | F, T | | | G's bottom | x | [m, f − m] |
| free, G below | G p0 | p0 = f | F, B | | | G's top | g + x | [g + m, g + f − m] |

The tree's edges between blocks are p0–p1, p1–p2 and (last piece)–G. Each gets one boundary:

| row | edge → boundary (the point halfway between its two ends) | free point, and its distances from the rims of its block |
|---|---|---|
| I | p0p1 → p0\|p1 (at t); p1G → p1\|G (at f, both pinned) | p1 at 2t: t above its bottom, f − 2t below its top; both ≥ m |
| II | p0p1 → p0\|p1 (t); p1p2 → p1\|p2 (t + m); p2G → p2\|G (f, pinned) | p0 at t − m: (t − m, m). p2 at t + 2m: (m, f − t − 2m) |
| III | p0p1 → p0\|p1 (g + c + m); p1p2 → p2\|p0 (g + c); p2G → G\|p2 (g, pinned) | p1 at g + c + 2m: (m, f − 2m − c). p2 at g + c − m: (c − m, m) |
| IV | p0p1 → p0\|p1 (g + f − r); p1p2 → G\|p0 (f − r − a + g); p2G → p2\|G (f − r − a, pinned) | p0 at g + f − 2r, which is r below its top: (a − r, r). p2 at f − r − 2a + g: (f − r − 2a + g, a − g) |
| top, free | the one edge at the one boundary | the free rows: x in [m, f − m] |

All these distances are at least m: in III, c = t − g − m runs over [2m, f − 3m]. In IV, a − r ≥ m and a − g ≥ m by the
choice of a; p2's lower distance is f − r − g − 2m ≥ m when a = g + m (as g ≤ f − 5m), and f − 3r − 2m + g ≥ m when
a = r + m > g + m (as f ≥ 12m, r ≤ 2m). Every piece has at least m ≥ μ nodes (IV: p2 = f − r − a ≥ m likewise).

* (a) over the boundary just above p0 cross: I, p0p1 (free end in p1); II, p0p1 (p0); III, p0p1 (p1) and p1p2 (p2);
  IV, p0p1 (p0) and p1p2 (p2). p2–G never crosses it.
* (b) the only edges with two pinned ends are (last piece)–G, between neighbours, the lower end on a top rim and the upper
  one on a bottom rim.
* (c) read off the table. (d) shown above.

**Coverage.** I, II, III, IV and "top" give [m, (f−m)/2] ∪ [2m, f−3m] ∪ [g+3m, g+f−2m] ∪ [g+f−2m, g+f−m] ∪ {s}. These
cover [m, s − m] because 2m ≤ (f − m)/2 and, **by g ≤ f − 6m**, g + 3m ≤ f − 3m. The two free rows cover [m, s − m]
because g + m ≤ f − m. ∎

**The repair (referee A).** The first writer asked g ≤ f − 8m and said it follows from g ≤ 9f/10. It does not in the
second theorem, where m can pass f/80. With g ≤ f − 6m it does (§3).

**Widening (b).** The junction rule of [8B] §2.4 is unchanged. Its argument for old edges with two pinned ends ("they
join neighbours, so they can be separated only if they cross the boundary above the root's block, which (a) forbids")
uses only that they join neighbours.

## 3. The composite in the four theorems

**The margins satisfy the lemma.** f ≥ ℓ for every end stretch, and W is the longest parent stretch.

| theorem | margin of an end stretch | W at most | so 6m is at most |
|---|---|---|---|
| first ([8B] §1) | 1.2 W | ℓ/800 | 0.009 f |
| second ([8B] §7) | 1.4 W | ℓ/100 | 0.084 f |
| third ([12B]) | 1.39 W | ℓ/400 | 0.021 f |
| top node | 1.2 w | ℓ/800 | 0.009 f |

So g ≤ 9f/10 gives g ≤ f − 6m and f ≥ 12m everywhere.

**Where each rough argument meets an end stretch.** First theorem: [8B] §2.5 counts the places missed, at most 3m for
root on top and 2m for a free root; the composite misses 2m of each. Second: [8B] §7.2 uses end places [m, s/2 − m/2] ∪
[s/2 + m/2, s − m] ∪ {s} and free roots [A, s − A] with A > m; the composite has them all. Third: [12B] §2 gives an end
stretch exactly [m, s − m] ∪ {s} and [m, s − m]. Top node: as the first theorem. In all of them branch sizes are lengths,
which now include g, and that is why conditions on the sizes of branches are read with the tips counted.

## 4. From rough to real

[8B] §3, with these changes. F is cut at the letter boundaries nearest the rough cuts. G is one block, never cut.

1. **The edge F–G** has two pinned ends on neighbouring blocks. By [8B] §3 (or Kotzig's Lemma 5) its sum is right exactly
   when the depth of its end in the lower block equals the place of its end in the upper block. Give both π: the
   α-labelling of G may be turned inside out (every place p becomes count − 1 − p, still α), so u can be put on place π
   or on depth π as needed.
2. **F's last piece** is asked for place or depth π instead of 0 or 1. Its other end is free (then its place q ≥ 8 and
   depth ≥ 7, by [8B] §3) or pinned on the opposite rim (row "top": it is the root, within 1 of the other end of its
   side). So counted from the side where π is counted, the other end is at least 5. As π ≤ 4, this is a pair of
   Statement D. The other pieces are asked for what they were asked for before.
3. **The count.** G has no free end and is not cut, so it adds no rounding error; an edge that skips G feels G's colour
   difference. A stretch is now at most three pieces and at most 2 nodes off per block, as in [12B] §4. With J junctions,
   K blocks and E the sum of colour differences, [8B] needs μ ≥ 8K + 2E + 20.
   * Inside one tree of height H (all three theorems): J ≤ 2^H − 1, parent pieces ≤ 2^H − 1, end pieces ≤ 3·2^H, tips
     ≤ 2^H. So K ≤ 6·2^H, E ≤ 8e·2^H + 2^H + d·2^H, and 8K + 2E + 20 ≤ 2^H (16e + 2d + 60).
     The theorem gives μ = (least parent stretch)/20 ≥ 2^H (24e + 2d + 80). ✓
   * With the top node: J ≤ 3·2^H − 2, parent pieces ≤ 3·2^H − 3, end pieces ≤ 9·2^H, tips ≤ 3·2^H. So K ≤ 18·2^H,
     E ≤ 24e·2^H + 3·2^H + 3d·2^H, and 8K + 2E + 20 ≤ 2^H (48e + 6d + 170).
     The theorem gives μ ≥ 2^H (80e + 6d + 250). ✓

Every piece has at least μ − 4 nodes, is a run of letters satisfying the letter conditions, and so meets Statement D as
before. Junctions are single nodes; G carries its own labelling. **So the tree has an α-labelling.** ∎

## 5. In the field's idiom, and credit

*Trees obtained from the trees of §43.10 by attaching at the end of each pendant lobster an α-tree, at a vertex labelled
within 4 of an end of its part, of order at most 9/10 of that lobster and with parts differing by at most d, admit
α-labelings once the joining paths are long enough in terms of d.* Method: stacking α-labelings by Kotzig's joining rule
(1973, Lemma 5), with the lobster pieces from README §43.4. A tip may itself be a lobster stretch with guests (README
§43.11, Theorem 1 gives π ≤ 4) if its colours differ by at most d. No new search of the literature was made; nearest
work is as listed in GUESTS.md and README §43.11.

**What d is for.** It is what this argument needs: a tip with a large colour difference shifts free places by about that
much. It is not a known limit.

## 6. Reader B's check

[`check_tips_B/check.cpp`](check_tips_B/check.cpp), written from this statement's sources; neither the writer's nor
referee A's program was opened or run. Command: `sh notes/proofs/check_tips_B/run.sh` (exit 0; about 12 minutes on 4 cores).
Own rough rule, table, junction and top-node rules, cuts, end places, tips and test from the
definition. Borrowed, only to propose piece labellings: the piece labeller of
[`check_long_arms_12_B/build.cpp`](check_long_arms_12_B/build.cpp) (an earlier reader B).

| what | size | result |
|---|---|---|
| the lemma, every root place, (a)–(d) from the line alone | every m from 2 to 7, f from 12m to 30m, g from 1 to f − 6m: 37,935 cases, 19 million rough labellings | all right |
| control: g = f − 5m | | 21 places have no row |
| whole trees, height 1 | 16 trees, 420,000 to 2.4 million nodes | all right |
| whole trees, height 1, parent stretches 20 μ (the theorem's relation) | 4 trees, 2.2 to 3.5 million | all right |
| whole trees, height 2 | 8 trees, 2.1 to 3.8 million | all right |
| whole trees, top node | 12 trees, 220,000 to 3.5 million | all right |
| control: tip turned the wrong way | 8 trees (2 where turning changes nothing) | all 6 others wrong |
| control: one free end moved by one place | 4 trees | all wrong |
| control: colour counts ignored in the joining edges | 4 trees | all refused |

Rows I, II, III, IV each occur in every group of whole trees; the row "top" (t = s) occurred in none, and is covered only
by the lemma run. Tips: one node, random trees to 16 nodes, stars joined at the centre and at a leaf on place 4, paths,
and lobster stretches up to 899/1000 of their host; colour differences up to about 200.

**How far below the theorem's sizes.** The theorem asks parent stretches of at least 4,160 nodes (H = 1, e = 1, d = 0)
and end stretches at least 100 times the parents, more in the first theorem and much more at larger heights. The trees
here use e = 3, d up to about 200, a μ of 788 or 2,948 that satisfies the count of §4 but not the theorem's
2^H (24e + 2d + 80) rule in every case, parent stretches of 2μ to 20μ (the theorem: at least 20μ) with end stretches 61
margins long, and only the parents' factor of 4. A passing labelling is tested on the whole tree, so this cannot pass a
wrong one; but the size rules themselves rest on the hand argument. No whole tree of height 3 or more.

**Machine and hand.** Machine-only: Statement D (not rerun). The lemma, the margins and the count are by hand above; the
runs only test them. A tip's α-labelling is a hypothesis.

## 7. Lead (small sizes only, not a proof): the 9/10 does not fall to one more row

Referee A suggested that a further arrangement for the places between f − 3m and g + 3m would remove the bound on g. An
exhaustive search (`check lead`) over every order of at most three parts and the tip, with every pinned or free choice, at
m = 2, f = 40 and m = 3, f = 60:

* at g = f − 4m every place the table misses is reached by some such order;
* at g = f, 2f, 4f **none** of the missed places is reached.

So a tip about as large as its stretch needs more than three parts, or another idea.
