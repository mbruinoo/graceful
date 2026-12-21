# The opening: which small starts of a tree are live

**What was found.**

1. **The opening is decided by where the largest unbuilt part hangs.** Call the *demand* of a placed vertex the number
   of vertices of T still to be hung on it (the sizes of the components of T − S at that vertex). Property **Q**: some
   vertex of largest demand sits on an end dot of the line. Random openings of 30- and 50-dot benchmark trees with 6
   to 11 dots, liveness decided by search from the opening:

   | class, dots | live with Q | live without Q |
   |---|---|---|
   | A, 50 | **119 of 122 (98 %)** | 356 of 604 (59 %) |
   | A, 30 | **131 of 136 (96 %)** | 374 of 659 (57 %) |
   | N, 50 | **19 of 22 (86 %)** | 56 of 371 (15 %) |
   | N, 30 | **62 of 87 (71 %)** | 100 of 567 (18 %) |

   Exactly, on all 12-dot trees (class A, 8-dot openings) 93 % against 59 %; class N on all 14-dot trees (6-dot
   openings) 87 % against 60 %. Only its close relatives do as well (the largest single component of T − S hangs on
   an end dot; demands monotone along the line, which is sharper but rare); centre, centroid, maximum degree,
   longest-path ends, ports and growth-placement restrictions do clearly worse (§4). As an exact implication either way it **Fails** at once (smallest
   counterexamples n = 5 to 7, §4), so it is a predictor, not a certificate. **Observation** (sampled; exact tables
   with bounds in §2, §4).
2. **As a whole-chain rule it costs nothing on small trees.** Rule **M**: every line of the chain has a vertex of
   largest demand on an end dot. M is stronger than the endgame's end-port rule R. Every tree on n ≤ 17 dots has an
   M-chain in classes B and A (48,629 of 48,629 at 17); in class N every tree on n ≤ 13, and it **Fails** at 14 on
   exactly the tree on which R failed (the X tree of `src/endgame` §5) and at 15 on its one-longer sibling. Stronger
   orderings of the demands die at once: demands monotone along the line **Fails** n = 9 (N), 10 (A); "valley"
   (decreasing to the middle) and "the two largest demands on the two end dots" **Fail** at 10. **Observation**
   (B, A: n ≤ 17; N: n ≤ 13).
3. **Leaf-adding form.** "For every tree and every leaf x, some M-chain has x in its last move": class A holds for
   every tree on n ≤ 13 (4,766 tree–leaf pairs at 13; the star excluded as a tool artefact, §6); class N **Fails** at
   n = 9 (tree 1-0 1-2 1-3 1-4 1-5 0-6 0-8 6-7, leaf 8; without M class N holds to 13). **Observation** (A, n ≤ 13).
   Under M the lines that M-chains reach are live (by M-chains) in 91 to 95 % of cases at 5 to 8 dots (all trees on
   11 dots, class A), against 70 to 90 % for unrestricted lines.
4. **Live openings are not restrictions of growth placements, and anchors do not decide.** (iii) Live lines that are
   the order-restriction of no growth placement of T exist at n = 6, dead lines that are restrictions of one-run
   growth placements at n = 6; one-run restriction is a good predictor (84 % live against 42 % at 8 dots, n = 12, N)
   and nothing more. (iv) "Every anchor lies on a live start edge" holds in classes N, B, A for every tree on n ≤ 12,
   **Fails** in N at n = 13 (tree 1-0 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12, anchor 12, start edge 11-12
   dead) and in A at 50 dots (spider S(5,9,11,24): the tip of the 9-leg is an anchor, its only start edge is dead,
   exhaustive search 61,216 nodes).
5. **Start edges.** Every start edge is live in B and A for every tree on n ≤ 12, in N on n ≤ 10; every dead start
   edge of N on n ≤ 14 (13 of them; bushiest 14-dot trees omitted) is a pendant edge, 12 of 13 with the leaf on a
   degree-2 vertex. On 30- and 50-dot spiders many start edges are dead (N at 50: 19 of 48 decided; A at 50: 6 of 48),
   at or near leg tips. No dead start edge met contains a centroid or centre vertex. "Start edge at a vertex of
   maximum degree is live" **Fails** at n = 14 (class N, edge 8-9 of 1-0 1-2 0-6 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10
   11-12 11-13). **Observation** for the centroid form (exact N n ≤ 14 with omissions, B and A n ≤ 12; sampled 30, 50).
6. **Use: Q builds lobsters as a move preference, hurts as a rule, and hurts class N either way.** On the fixed
   benchmark at 100 dots, class A, preferring children with Q in the move order (`--qw`, nothing forbidden) builds
   **all 10 lobsters in each of 4 runs** (two bonus sizes × two seeds) against 4 and 7 of 10 without it; random trees
   stay within run-to-run noise (11 to 15 of 20 against 13 and 16). Totals over two seeds: 94 and 93 of 120 against
   86 of 120 (seed 1 alone: 49 against 40; seed 2: 45 and 47 against 46). As a hard rule (every line, or the first 20 dots) M is worse everywhere: class A at 100 dots 32
   and 25 of 60, class N at 50 dots 41 and 46 of 60 against 58, at 100 dots 14 against 19; the only family it helps is
   lobsters (A at 100: 10/10 with the rule). In class N even the soft preference costs (48 of 60 at 50 against 58).
   **Observation** (one benchmark, sampled trees).
7. **Dead openings are common and do not get rarer as trees grow.** Class N, fraction of buildable openings that are
   live, 6 dots: 0.711, 0.718, 0.714 on all trees of 12, 13, 14 dots. Random-walk openings of 50-dot trees with 10
   dots: class N 12 live, 128 dead, 109 undecided; class A 155 live, 133 dead. The smallest dead three-dot opening of
   class A lives on an 8-dot tree and is the cleanest picture of Q (§3).

Nothing here is refereed. Every number comes from a script in this folder (§8); expectations were written before
the runs in [`expected.md`](expected.md) (items 4 and 5 say where none was).

---

## 1. Setting and tools

Lines, brackets, sorted gaps, single inserts T2, near-miss N, classes T (T2 only), N, B, A: as in
[`src/bigbuild/WRITEUP.md`](../bigbuild/WRITEUP.md); live / dead as in [`src/endgame/WRITEUP.md`](../endgame/WRITEUP.md).
An *opening* is a pair (S, L): S a subtree of T on s dots, L a line of S reachable from a start edge by moves of the
class. It is **live** if some chain of the class continues it to T. Openings are counted up to automorphism of T and
mirror (the tools explore one representative of each class of isomorphic children, as bigbuild does).

The **demand** of a vertex v of S is the number of vertices of T − S whose path to S ends at v. Features of an
opening relative to T (`mine_lib.py`): `maxdem_end` = Q; `bigcomp_end` (the largest single component of T − S hangs
on an end dot); `endport` (an end dot has demand); `dem_monotone`, `dem_valley` (demands along the line monotone, or
non-increasing then non-decreasing); `maxdem_port` (a vertex of largest demand has a T2 slot); `all_waiting_ported`;
`centre`, `centroid`, `maxdeg`, `diamend` (S contains one); `centroid_end`, `maxdeg_end` (one on an end dot);
`one_waiting`; `restr_*` (L is the order-restriction of a graceful labelling / growth placement / R-run growth
placement of T, `restrict.cpp`).

Tools (all in this folder): `op.cpp` is `src/endgame/eg.cpp` plus

| option | what it does |
|---|---|
| `--opening SMAX` | decide every reachable line of every tree exactly (memoised, as `--classify`); print every line with at most SMAX dots and its status |
| `--sample K LIST CAP` | K random walks per tree from random start edges (at each step a single insert or a two-leaf move with probability ½ each when both exist, uniform within the kind), recording the line when it first reaches each size in LIST; then decide the deepest recorded line first by restarted depth-first search from it (Luby restarts of 1,000 nodes, CAP seconds): L = a chain was found, D = the search space was exhausted, U = undecided; a live line makes every earlier line of the walk live |
| `--rule opening=S:Q` | (in `rules.h`) every line with at most S dots satisfies Q: `maxend` (= Q, M when S ≥ n), `mono`, `valley`, `ends2`, `endport` |

`restrict.cpp` enumerates every graceful labelling of T and marks each opening that is the order-restriction of one
(`ext`), of a growth placement (`grow`, README §3, §8: the brackets of length ≥ k form a subtree for every k), and of
an R-run growth placement (`run1..3`, README §11); it also lists the anchors (README §8). Checks: no live opening is
non-extendable in any of the files (classes T, N, B, A at n ≤ 12, N at 13), as it must be; the anchor sets agree with
`src/anchors.cpp` on every tree with 8 to 11 dots (411 trees, 0 differences).

## 2. Exact openings, all trees

`./op CLASS --opening 8 < trees`, `python3 livefrac.py`. Fraction of buildable openings (up to automorphism) that are
live, by number of dots s:

| class, trees | s = 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| T, n = 12 (547 of 551 buildable) | 0.961 | 0.924 | 0.775 | 0.630 | 0.535 | 0.464 | 0.454 |
| N, n = 12 | 1.000 | 0.998 | 0.942 | 0.820 | 0.711 | 0.593 | 0.541 |
| B, n = 12 | 1.000 | 0.999 | 0.969 | 0.910 | 0.862 | 0.768 | 0.705 |
| A, n = 12 | 1.000 | 0.999 | 0.970 | 0.914 | 0.871 | 0.785 | 0.730 |
| N, n = 13 (1,300 of 1,301 trees) | 1.000 | 0.998 | 0.947 | 0.830 | 0.718 | 0.586 | 0.503 |
| N, n = 14 (3,062 of 3,159 trees) | 1.000 | 0.999 | 0.948 | 0.833 | 0.714 | 0.566 | 0.459 |

Omitted trees: the bushiest (the star at 13; 97 trees at 14), whose reachable line sets did not fit in 15 GB because
the automorphism reduction picks one child of each class but not one *line* of each class. Count of openings at
n = 14, class N: 29,397 start edges, 7.6 million 8-dot lines. Dead start edges: N has 1 at n = 11, 0 at 12, 4 at 13,
8 at 14; B and A have none on n ≤ 12; T has 165 at 12.

Reading. The fraction at fixed s hardly moves with n (class N, s = 4, 5, 6: 0.942, 0.947, 0.948; 0.820, 0.830, 0.833;
0.711, 0.718, 0.714): on these sizes, whether a 4- to 6-dot opening dies does not depend on how much of the tree is
still to come.

## 3. The picture: one dead three-dot opening

T = 1-0 1-2 1-3 0-4 0-6 4-5 6-7 (8 dots: vertex 0 with two arms 0-4-5 and 0-6-7 and a neighbour 1 carrying two
leaves). S = {0, 4, 5}, the path 5-4-0. Demands: 0 carries the rest of the tree (5 vertices), 4 and 5 nothing. S has
two graceful lines up to mirror:

```
 slot:   0   1   2                    slot:   0   1   2
         5   0   4                            0   5   4
         └───────┘ 2                          └───────┘ 2
             └───┘ 1                              └───┘ 1
 demand: 0   5   0     DEAD in A              5   0   0     LIVE in A
```

The left line puts the demand on the middle dot: dead in class A (`echo "1-0 1-2 1-3 0-4 0-6 4-5 6-7" | ./op A --from
5,0,4`: 34 nodes, exhaustive, the same with `--generic`); the right line puts it on an end dot: live (10 nodes). This
is the smallest dead three-dot opening in class A (none on n ≤ 7; 1, 1, 3, 3 on all trees of 8, 9, 10, 11 dots). On all 12-dot
trees every dead three-dot opening of class A (6 of them) has the same shape, a three-dot path whose only vertex with
demand sits on the middle dot; every three-dot opening with Q is live there (7,608 of 7,608), and with four dots
13,628 of 13,629.

## 4. What a live opening looks like: tables and the tournament

### 4.1 Exact (all trees), P(live | feature) against P(live | not feature)

`python3 mine.py out/op12_A.txt 2 8`, `out/op14_N.txt 2 6`:

| feature | A, n = 12, s = 5 | s = 6 | s = 8 | N, n = 14, s = 4 | s = 5 | s = 6 |
|---|---|---|---|---|---|---|
| Q (`maxdem_end`) | **1.00 / 0.84** | **0.98 / 0.78** | **0.93 / 0.59** | **0.99 / 0.89** | **0.95 / 0.73** | **0.87 / 0.60** |
| demands monotone | 1.00 / 0.90 | 0.99 / 0.85 | 0.97 / 0.70 | 0.99 / 0.93 | 0.97 / 0.81 | 0.94 / 0.69 |
| end port | 0.97 / 0.70 | 0.94 / 0.68 | 0.86 / 0.53 | 0.97 / 0.82 | 0.88 / 0.61 | 0.78 / 0.51 |
| largest component on an end dot | 0.99 / 0.84 | 0.98 / 0.79 | 0.92 / 0.62 | 0.99 / 0.90 | 0.95 / 0.74 | 0.89 / 0.61 |
| largest demand ported | 0.96 / 0.68 | 0.94 / 0.63 | 0.84 / 0.45 | 0.99 / 0.62 | 0.90 / 0.51 | 0.81 / 0.39 |
| contains a centroid | 0.93 / 0.72 | 0.87 / – | 0.73 / – | 0.97 / 0.88 | 0.85 / 0.70 | 0.72 / 0.60 |
| contains a max-degree vertex | 0.93 / 0.77 | 0.88 / 0.60 | 0.73 / 0.29 | 0.96 / 0.92 | 0.85 / 0.73 | 0.72 / 0.56 |
| a max-degree vertex on an end dot | 0.93 / 0.87 | 0.89 / 0.83 | 0.73 / 0.73 | 0.95 / 0.94 | 0.84 / 0.82 | 0.71 / 0.72 |
| contains an end of a longest path | 0.86 / 0.95 | 0.83 / 0.91 | 0.72 / 0.77 | 0.91 / 0.96 | 0.77 / 0.86 | 0.68 / 0.74 |
| restriction of a one-run growth placement (N, n = 12) | | | | 0.97 / 0.84 (s=4) | 0.94 / 0.67 | 0.89 / 0.58 |

(– : every 6- or 8-dot subtree of a 12-dot tree contains a centroid.) "Demands monotone" is slightly sharper than Q
where it applies but applies to few openings (at 50 dots to 25 of 726 sampled 6- to 11-dot openings); the max-degree
vertex helps only by being inside S, and putting it on an end dot does nothing.

### 4.2 Sampled 30- and 50-dot trees

`./sample.sh CLASS SIZE 5 CAP` on the 60 bigbuild benchmark trees per size (20 random, 10 each caterpillars, spiders,
lobsters, T(a,b,L)), 5 walks per tree, caps 2 s (30) and 4 s (50) per decision; `python3 samp.py`. Live / dead /
undecided, sizes 7–8 pooled as 8 and 9–11 as 10:

| class, dots | s = 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| A, 30 | 296/3/1 | 152/4/2 | 223/11/2 | 133/28/2 | 161/56/2 | 181/80/2 | 163/154/7 |
| A, 50 | 287/6/7 | 167/6/8 | 171/6/11 | 165/28/14 | 125/45/10 | 195/73/24 | 155/133/46 |
| N, 30 | 284/11/5 | 262/31/7 | 158/35/9 | 115/93/12 | 73/119/16 | 54/197/10 | 35/176/7 |
| N, 50 | 203/19/78 | 165/26/105 | 90/15/72 | 46/72/104 | 36/75/73 | 27/115/111 | 12/128/109 |

By family (class A at 50 dots, s = 10): random 77/31/6, caterpillar 26/23/6, spider 2/46/3, lobster 40/15/11,
T(a,b,L) 10/18/20; class N at 50, s = 10: random 4/56/38, caterpillar 2/23/9, spider 4/26/0, lobster 1/13/47,
T(a,b,L) 1/10/15 (full tables `out/samp_*.txt`). Spiders are the family whose openings die first: class N at 50 dots,
19 of 48 decided spider start edges are dead. Expected (`expected.md` item 3): N at 50, 30 % live at s = 10 with many
undecided; actual 12 / 128 / 109 — much worse: random-walk openings of 50-dot trees are nearly all dead by 10 dots in
class N. Class A expected 70 % at s = 10, actual 54 % of decided.

Features over decided sampled openings, s = 6..11 (P(live | f) / P(live | not f)):

| feature | A, 30 | A, 50 | N, 30 | N, 50 |
|---|---|---|---|---|
| Q | **0.96 / 0.57** | **0.98 / 0.59** | **0.71 / 0.18** | **0.86 / 0.15** |
| largest component on an end dot | 0.95 / 0.57 | 0.98 / 0.59 | 0.66 / 0.19 | 0.85 / 0.14 |
| demands monotone (rare) | 0.90 / 0.63 | 1.00 / 0.64 | 0.92 / 0.23 | 1.00 / 0.18 |
| end port | 0.83 / 0.50 | 0.86 / 0.53 | 0.36 / 0.19 | 0.39 / 0.12 |
| contains a centroid | 0.72 / 0.55 | 0.72 / 0.62 | 0.22 / 0.28 | 0.17 / 0.20 |
| contains a max-degree vertex | 0.65 / 0.61 | 0.74 / 0.58 | 0.21 / 0.30 | 0.16 / 0.21 |
| only one vertex with demand | 0.52 / 0.66 | 0.48 / 0.67 | 0.36 / 0.23 | 0.43 / 0.15 |

The two 50-dot dead lines below (class N, random tree 0 of the benchmark) show the pattern: both end dots saturated,
the demand on an inner dot.

```
 30 29 28 43  8  0        demands  0  4  1  5 34  0     DEAD (N, exhaustive)
 43 30 29 15 10 45 20 11 0   demands  0 0 41 0 0 0 0 0 0     DEAD
 43 30 10 45 20  0        demands  0  0  0  0  2 42     LIVE
```

### 4.3 Tournament (one sentence each, killed by the smallest counterexample)

Exact rows of all trees n = 5..12, classes N and A (`python3 tourney.py out/rsmall_A.txt out/r12_A.txt`); "smallest" =
fewest tree dots, then fewest opening dots.

| candidate | N | A |
|---|---|---|
| an opening with Q is live | **Fails** n = 6: tree 0-1 0-3 0-5 1-2 3-4, line 3 1 5 0 | **Fails** n = 7: tree 0-1 0-3 0-5 0-6 1-2 3-4, line 5 3 1 2 0 |
| a live opening has Q | **Fails** n = 5: path 4-3-0-1-2, line 3 1 0 4 | same |
| demands monotone ⇒ live | **Fails** n = 6 (as for Q) | **Fails** n = 8: tree 0-1 0-5 0-7 1-2 1-3 1-4 5-6, line 5 1 3 7 2 0 |
| demand valley ⇒ live | **Fails** n = 6 | **Fails** n = 8: tree 0-1 0-4 0-7 1-2 2-3 4-5 4-6, line 4 3 1 2 5 0 |
| largest component on an end dot ⇒ live | **Fails** n = 6 | **Fails** n = 8 (same tree and line as valley) |
| end port ⇒ live | **Fails** n = 6 | **Fails** n = 7: tree 0-1 0-4 0-6 1-2 2-3 4-5, line 4 1 6 0 |
| every waiting vertex has a T2 slot ⇒ live | **Fails** n = 7: path 3-2-1-0-4-5-6, line 1 4 2 3 0 | same |
| contains a centroid / centre / max-degree vertex ⇒ live | **Fails** n = 5: tree 0-1 0-3 0-4 1-2, line 3 1 4 0 | same |
| restriction of a (one-run) growth placement ⇒ live | **Fails** n = 6: tree 0-1 0-4 1-2 1-3 4-5, line 1 2 0 3 | same |
| live ⇒ restriction of a growth placement (any number of runs) | **Fails** n = 6: path 3-2-1-0-4-5, line 4 2 1 5 0 | same |
| live ⇒ restriction of some graceful labelling of T | holds (it must) | holds |

Every sufficient condition dies on a tree barely larger than the opening. The tournament has no survivor of the form
"Q ⇒ live"; the survivors are statistical (§4.1, §4.2) and the chain rule of §5.

## 5. Hypotheses (i)–(iv) of the brief

* **(i) Demand ordering.** "Largest demand at an end" (Q) is the strongest form found, as a predictor. Fully monotone
  or valley-shaped demand is sharper when it applies, but rare, and as a chain rule it dies at n = 9 (N) and 10 (A).
  Alternating "staircase" orders were not separated out: the valley test contains them and failed first.
* **(ii) Start edge at a maximum-degree vertex or a centroid, on an end slot.** Every start edge has both dots on end
  slots. No dead start edge met contains a centroid or a centre vertex (exact: N, n ≤ 14 with omissions; B, A,
  n ≤ 12; sampled: every class and size). "Contains a max-degree vertex ⇒ live" **Fails** at n = 14 in N (one tree).
  All dead start edges on n ≤ 14 are pendant edges. At 50 dots, dead start edges also lie inside spider legs.
* **(iii) Growth restrictions.** **Fails** both ways at n = 6 (tournament); one-run restrictions are a good predictor
  only. Live lines that restrict no growth placement: 13 of 28,978 live 3-dot lines at n = 13 (N), 290,488 of
  1,333,376 at 8 dots.
* **(iv) Anchors.** Holds for N, B, A on n ≤ 12; **Fails** at n = 13 in N (one tree, §0 item 4) and at 50 dots in A.
  Every vertex on n ≤ 12 without a live start edge in N is a non-anchor (one such vertex, n = 11); T2-only fails at 7.

## 6. Theory: M as a chain property, and its leaf-adding form

**Statement.** For a tree T, an *M-chain* is a build chain in which every line L (of a subtree S) has a vertex of
largest demand on an end dot. M concerns the pair (T, L) only through S, the line and the sizes of T − S; it implies
the end-port property of `src/endgame` §5 (a vertex of positive largest demand on an end dot is an end port) whenever
something is still missing.

**Chain form** (`./op CLASS --exhaust --rule opening=n:maxend < trees`):

| class | all trees with an M-chain | first failure |
|---|---|---|
| T | n ≤ 6 | n = 7 (one tree) |
| N | n ≤ 13 | n = 14: exactly one tree, 1-0 1-2 0-8 2-3 3-4 3-6 4-5 6-7 8-9 9-10 9-12 10-11 12-13 (the endgame X tree); n = 15: one tree, 1-0 1-2 0-8 2-3 3-4 3-6 4-5 6-7 8-9 9-10 10-11 10-13 11-12 13-14 |
| B | n ≤ 17 (48,629 trees) | none found |
| A | n ≤ 17 (48,629 trees) | none found |

Variants killed (first failing n, class N / A): demands monotone 9 / 10 (N: 1-0 1-2 0-4 0-7 2-3 4-5 5-6 7-8;
A: 1-0 1-2 1-5 0-7 2-3 2-4 5-6 7-8 8-9); valley 10 / 10 (1-0 1-2 1-3 0-4 0-7 4-5 4-6 7-8 7-9); the two largest
demands on the two end dots 10 / 10. M sits between the end-port rule R (weaker, same failures in N) and these.

**Leaf-adding form** (`python3 leaflast.py CLASS n opening=n:maxend`): for every tree T and every leaf x of T (one
per automorphism orbit), some M-chain of T has x in its last move. This is the form that would turn M into an
induction step (remove x, build T − x by an M-chain, add x last). Results:

| class | holds for | first failure |
|---|---|---|
| A | every tree, n ≤ 13 (4,766 tree–leaf pairs at 13) | none found |
| N, with M | n ≤ 8 | n = 9: 1-0 1-2 1-3 1-4 1-5 0-6 0-8 6-7, leaf 8 (the endgame's Q2 tree) |
| N, without M | n ≤ 13 | none found |

The star fails in every row as a tool artefact: when a rule names a leaf, the start-edge list (one edge per
automorphism class) offers only an edge containing that leaf, which `lastleaf` forbids; the star is trivially built
with any leaf last.

**Why M might be the right shape** (no argument, only the mechanism): an end dot with demand always has a T2 slot at
the far end gap (count 0, distance m), so the vertex that must still receive most of the tree keeps a guaranteed
supply of slots; a line whose ends are saturated can change its ends only through a two-leaf move whose leaf hangs on
the dot next to an end. The dead examples of §3 and §4.2 are of this kind. Under M, M-reachable lines are M-live in
91–95 % of cases at 5–8 dots (all trees on 11 dots, class A, `out/opM11.txt`), against 70–90 % for all lines; the
restriction removes most of the dead branches but not all (0.8 % of start edges have no M-continuation).

## 7. Use: M as a search rule

Benchmark: `bench.sh` on the fixed bigbuild sets (`../bigbuild/bench/`, 60 trees per size), 4 trees at a time, seed
1, caps 20 s (50 dots) and 30 s (100 dots); every run uses this folder's `op` binary, baselines rerun with it; tables
by `../bigbuild/summarize.py` (`out/sum_*.md`). M = rule `opening=1000:maxend` (every line), M20 = `opening=20:maxend`
(lines with at most 20 dots), soft = `--qw W`: a child line with Q gets W added to bigbuild's move-ordering score
(the score is 100 per waiting vertex with a T2 slot minus 1,000 per waiting vertex without one, plus the number of T2
moves, plus up to 300 of noise; W = 1,000 is worth one portless waiting vertex, W = 10^6 makes Q decide first).

| class, dots, method | baseline | M | M20 | soft W = 1,000 | soft W = 10^6 |
|---|---|---|---|---|---|
| A, 100, dfs (seed 1) | 40/60 | 32/60 | 25/60 | **49/60** | 46/60 |
| A, 50, dfs | 60/60 | 59/60 | | | |
| N, 50, jump | **58/60** | 41/60 | 46/60 | 48/60 | 43/60 |
| N, 100, jump | **19/60** | 14/60 | | | |

By family, class A at 100 dots:

| family | baseline | M | M20 | soft 1,000 | soft 10^6 |
|---|---|---|---|---|---|
| random (20) | 13 | 1 | 2 | **15** | 12 |
| caterpillar (10) | 10 | 10 | 10 | 10 | 10 |
| spider (10) | 3 | 2 | 3 | 4 | 4 |
| lobster (10) | 4 | **10** | 1 | **10** | **10** |
| T(a,b,L) (10) | 10 | 9 | 9 | 10 | 10 |

Class N at 50 dots, random trees: baseline 20/20, M 12, M20 13, soft 16 and 10; at 100 dots the rule M builds 2 of
10 T(a,b,L) against 9 (these double stars want both hubs inside the line, so the largest demand cannot stay outside).

Second seed (`--seed 2`), class A at 100 dots, same caps (`out/sum_A100_seeds.md`):

| family | baseline seed 1 / 2 | soft 1,000 seed 1 / 2 | soft 10^6 seed 1 / 2 |
|---|---|---|---|
| random (20) | 13 / 16 | 15 / 11 | 12 / 13 |
| caterpillar (10) | 10 / 10 | 10 / 10 | 10 / 10 |
| spider (10) | 3 / 4 | 4 / 4 | 4 / 4 |
| lobster (10) | 4 / 7 | **10 / 10** | **10 / 10** |
| T(a,b,L) (10) | 10 / 9 | 10 / 10 | 10 / 10 |
| all (60) | 40 / 46 | 49 / 45 | 46 / 47 |

The seed moves the baseline by 6 trees, so the seed-1 gain (49 against 40) is mostly noise outside the lobsters. What
survives two seeds: every lobster is built under the Q preference (40 of 40 lobster runs against 11 of 20), and
T(a,b,L) 40 of 40 against 19 of 20; random trees and spiders are unchanged within noise.

Expected (`expected.md` item 6): A at 100 with M 45 ± 4 (actual 32: wrong), N at 50 with M 55 to 58 (actual 41:
wrong), prefix within 3 of baseline (actual −15 and −12: wrong). The soft runs were added after the rule failed.

Reading. The rule fails although openings with Q are live 98 % of the time, for two reasons visible in the tables:
(1) a hard rule removes the score's own preferred line whenever it violates Q, and the score (ports first) already
finds live lines most of the time; (2) M is a whole-chain constraint whose cost comes late: the undecided M searches
stop 10 to 11 dots short at 100 dots against 2.6 to 6.5 without it, and in class N, where M-chains fail to exist from
14 dots and the leaf-adding form from 9, it cuts live lines the search needs. As a tie-breaker inside the score,
Q costs nothing where the score is sure and decides where it is not. Why lobsters in particular gain (4 → 10 under
every Q variant except M20) was not examined; a guess is that a lobster's spine vertices carry most of the demand and
the ports-first score does not keep the heaviest of them on an end dot.

## 8. How to run

```sh
cd src/opening
g++ -O2 -o op op.cpp && g++ -O2 -o restrict restrict.cpp
python3 ../gentrees.py 12 | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees12.txt   # likewise 5..17
./op N --opening 8 < out/trees12.txt > out/op12_N.txt          # §2 (T, N, B, A at 12: 1.5 to 5 min each; N at 14: about 30 min, 9 GB)
python3 livefrac.py out/op12_*.txt                              # §2 table
python3 mine.py out/op12_A.txt 2 8                              # §4.1
./restrict < out/op12_N.txt > out/r12_N.txt; python3 restab.py out/r12_N.txt   # growth restrictions
python3 tourney.py out/rsmall_N.txt out/r12_N.txt               # §4.3 and (iv)  (rsmall: n = 5..11 concatenated)
python3 startedge.py out/op14_N.txt out/sample_N_50.txt          # §5 (ii)
./sample.sh A 50 5 4 3; python3 samp.py out/sample_A_50.txt 1   # §4.2 (about 25 min with 3 jobs; N at 50: about 1 h)
./op A --exhaust --cap 600 --rule opening=17:maxend < out/trees17.txt   # §6 chain form
python3 leaflast.py A 13 opening=13:maxend                       # §6 leaf-adding form
./op A --opening 11 --rule opening=11:maxend < out/trees11.txt > out/opM11.txt   # §6 M-live fraction
./runbench.sh; python3 ../bigbuild/summarize.py out/h_*.res     # §7
```

Files: `op.cpp`, `rules.h`, `restrict.cpp`, `feat.py`, `mine_lib.py`, `mine.py`, `livefrac.py`, `restab.py`,
`tourney.py`, `samp.py`, `startedge.py`, `leaflast.py`, `sample.sh`, `bench.sh`, `runbench.sh`, `expected.md`,
`to_scratch.py`, `to_scratch2.py`. Raw output goes to `out/` (not committed).

### 8.1 Regenerating the bulk tables (not kept anywhere)

The exhaustive tables are too large for the scratch store (about 23 million openings, about 1.4 GB as text) and are
not committed. They are deterministic; these commands rebuild them from the committed code. Times are on 4 cores.

```sh
cd src/opening && mkdir -p out && g++ -O2 -o op op.cpp && g++ -O2 -o restrict restrict.cpp
for n in 5 6 7 8 9 10 11 12 13 14 15 16 17; do
  python3 ../gentrees.py $n | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees$n.txt; done
# exact live/dead verdict of every opening with at most 8 dots
for C in T N B A; do for n in 5 6 7 8 9 10 11; do ./op $C --opening 8 < out/trees$n.txt; done > out/opsmall_$C.txt; done
for C in T N B A; do ./op $C --opening 8 < out/trees12.txt > out/op12_$C.txt; done      # 1.5 to 5 min each
./op N --opening 8 < out/trees13.txt > out/op13_N.txt                                    # runs out of memory on the star; out/op13_N_tail.txt holds 2 trees run separately
./op N --opening 8 < out/trees14.txt > out/op14_N.txt                                    # about 30 min, 9 GB; the 97 bushiest trees run out of memory
# the same openings joined to graceful labellings (growth, 1-, 2-, 3-run restriction, extendable; anchors per tree)
for C in T N B A; do ./restrict < out/opsmall_$C.txt > out/rsmall_$C.txt; ./restrict < out/op12_$C.txt > out/r12_$C.txt; done
./restrict < out/op13_N.txt > out/r13_N.txt
# every line reachable under chain rule M (opM) and without it (opA), class A, every opening size
for n in 9 10 11; do ./op A --opening $n --rule opening=$n:maxend < out/trees$n.txt > out/opM$n.txt
                     ./op A --opening $n < out/trees$n.txt > out/opA$n.txt; done
# sampled openings on the benchmark trees (about 25 min for A at 50 with 3 jobs; N at 50 about 1 h)
for C in N A; do for D in 30 50; do ./sample.sh $C $D 5 4 3; done; done
```

**Saved in the scratch store** (`tools/scratch`; runs named `src/opening: python3 to_scratch.py MODE` and
`src/opening: python3 to_scratch2.py MODE`; the header of each script describes its rows): killed rules with smallest
counterexamples (`kill`, 21 rows plus 18 leaf-adding failures), sampled dead openings (`dead`, 1,750) and live or
undecided ones (`line`, 5,006), per-tree benchmark outcomes (`stat`, 1,020), every dead start edge (246) and every
dead 3- and 4-dot opening (26,603) in the exact tables (`dead`), one summary row per tree and table with live/dead
counts by size split by Q (`opening_summary`), a uniform sample of 200,000 dead and 200,000 live 12-dot openings with
their Q flag (`opening`), every line reachable under M at n = 9..11 (`mreach`, packed per tree, split in parts), and the
feature, tournament and leaf-adding text tables (`stat`). Not saved: full move sequences of chains (never kept on disk)
and the exact tables beyond these extracts.
