# Lopsided junctions above one another

**Found.** Lopsided junctions can be stacked, any number of them, each with its small stretch about eight times shorter
than the one below it, and no bound on how much the big side outweighs any of them. The big side at the bottom of the
stack may also be a balanced junction of two such stacks: turn it **upside down** and slip the small stretch under its
parent stretch. The upward order of the small stretches matters: reversed, most places are lost.

**Status:** a written argument by one worker, no referee yet; computer-assisted through Statement D only. A big side with
three levels of junctions above its end stretches is **not** covered (§5).

![what may sit on the big side, and what may not](../../figures/long_arms16.png)

![a stack beside one real tree of its shape and its linear diagram](../../figures/long_arms16_example.png)

The 28-node example ([`long_arms16_example.py`](../figs/long_arms16_example.py), labelling found by search and re-checked) shows how
the parts correspond: each stretch fills one block at each end of the line. Its block order is not that of §2, and its stretches are far too short for the theorem.

It rests on [page eight](../../notes/proofs/long_arms_8_B_29dec.md) (cited [8]),
[page fifteen](LONG_ARMS_15.md) §§2-3 and the three-piece stretch of
[page twelve](../../notes/proofs/long_arms_12_B_29dec.md).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, rough labelling, (a)-(d), root on top at z, root free | as in [8] §§0-2 | |
| lopsided junction | one of its two branches is a single end stretch S, marked as small; the other is its **big side** B | S 320 nodes, B 100,000 |
| σ | S + w (w the junction's parent stretch): the length an insertion adds | |
| room σ | every cut edge crossing the gap above the root's block can have its free end moved by σ | |
| R_σ(Z) | the places z of [0, \|Z\|] where Z has its root on top with room σ | |
| stack (class 𝒜) | an end stretch; a junction of two end stretches; a lopsided junction whose big side is a stack | |
| class ℬ | a junction of two stacks; a lopsided junction whose big side is in ℬ | |
| lost | total length of [0, \|Z\|] missing from a set | |

## 1. Theorem

Let T be as in [8] §1 (or three such branches at one [top node](../../notes/proofs/top_junction_B_29dec.md)), H its
height, with some junctions marked lopsided. Suppose

1. the big side of every lopsided junction is in 𝒜 or ℬ;
2. every marked S has at most ℓ₀/(100·8^H) nodes, ℓ₀ the fewest nodes on an unmarked end stretch;
3. if a lopsided junction J′ lies inside the big side of a lopsided junction J, then S of J has at most an eighth of the
   nodes of S of J′ (**the small stretches grow downward**);
4. conditions 1, 2 and 5 of [8] as they stand (S counts in ℓ); condition 3 (the 2.9) at every unmarked junction, nothing
   at the marked ones; condition 4 with 400 e + 1500 for 320 e + 1200.

**Then T has an α-labelling.** Nothing bounds |B|/S at any marked junction.

## 2. Rows

Everything below is up to lengths of order σ* + W, where σ* is the sum of the σ's along one stack (at most 8/7 of the
largest, by condition 3, plus parent stretches) and W the longest parent stretch.

**End stretch** ([15] §2.1): R_σ(s) is all of [0, s] but at most 4 (v + σ), v the parent stretch of the join above it.

**Page eight's join** of P (root on top at t) and F (free) , parent stretch v:

| F's line | z | needs | edges that cross above the new root |
|---|---|---|---|
| below P's | \|F\| + t + v | t ≤ \|F\| | P's only |
| above P's | t + v | t ≥ \|P\| − \|F\| | P's, and junction-to-F |

So a **below** row keeps room σ if P does, whatever F is. An **above** row keeps it only if F is an end stretch (a
junction's free root sits in a parent stretch far shorter than σ).

**Inside** (marked junction, [15] §2.3): B with its root on top at z_B and room σ + σ_N; S with its root on top at
t = v/2, put with u and N's parent stretch R just above B's root block R_B; B's root set free in R_B. Root of N at
z_B + t + w, with room σ: the edges above R are B's (which moved, hence the room σ + σ_N asked of B) and S's own, whose
free end stays in a piece of length about S. S's edge is moved by each later insertion, by at most σ* − σ in all, which
is under S/4 by condition 3. When B is an end stretch, R_B is its root's piece (the three-piece shape, piece length
1.4·8w, or the low two-piece shape), v read as 8 w.

**Upside down** (new; used only with σ = 0). Take B with its root on top at z_B and room σ_N and turn the whole line
upside down: order reversed, "top rim" and "bottom rim" exchanged. Halfway and (a)-(d) read the same way mirrored, and
the root is at the **bottom** of R_B, at y = |B| − z_B. Just below R_B put, from the bottom: S as one block with its root
on top, u, R. Join S's root to u, u to R, and u to B's root, now set free in R_B, w above its lower rim.

* S-u and u-R are pinned pairs between neighbours: (b). R_B keeps one pinned end (to B's junction, now at its top) and
  has one free end: (c). The new free point is w deep: (d).
* B's cut edges that straddle the insertion are the mirror images of those that crossed above R_B, so each can move its
  free end by σ_N. The boundaries S + w and the three new edges are matched as in the inside row.
* Every edge crossing above R has a free end: (a). So N is an ordinary branch for every join above it.

The root of N is at **y + S + w = |B| − z_B + S + w**.

## 3. What each class reaches

**A stack has every place:** R_σ(Z) misses little. End stretch: above. Two end stretches X ≥ Y (X ≤ 2.9 Y): all four rows
of page eight keep room, since each F is an end stretch; they give z in [0, Y], [Y, 2 Y], [X − Y, X] and [X, X + Y],
which is everything when X ≤ 3 Y. Marked junction over a stack B: the inside row gives z_B + t + w for z_B all over
[0, |B|]; "S first, B below" (z = |B| + t + w, t over S, B free) gives [|B|, |N|] and keeps room. ∎

**ℬ, base.** B = (Q₁, Q₂), two stacks, Q₁ ≥ Q₂. The two below rows keep room: with F = Q₁ they give
[Q₁, Q₁ + Q₂], with F = Q₂ (t ≤ Q₂) they give [Q₂, 2 Q₂]. So R = R_σ(B) has [Q₂, 2 Q₂] and [Q₁, |B|]. Its mirror
|B| − R has [Q₁ − Q₂, Q₁] and [0, Q₂]. **Together: [0, |B|]**, since Q₁ ≤ 3 Q₂.

![a balanced big side: the places seen right way up and upside down](../../figures/long_arms16b.png)

**ℬ is closed under marked junctions on top.** Let R_σ(B) together with |B| − R_σ(B) be everything. For N = (S, B): the
inside row gives R_σ(B) shifted by t + w, and "S first, B below" gives [|B|, |N|], so R_σ(N) contains R_σ(B) and
[|B|, |N|] (shifts of order S). Hence |N| − R_σ(N) contains |B| − R_σ(B) up to a shift of order S. So N has the same
property. ∎

**Every place, for the joins above.** For a marked junction over B in ℬ: the inside row gives R, the upside-down row
|B| − R (both up to shifts of order S), "S first, B below" gives [|B|, |N|]. So the root of N can be put on top anywhere
but a little: an ordinary branch for [8]. (Over a stack this is already the first paragraph.)

**The loss.** Every step above uses at most the two orientations of the sets of its two branches and adds margins and
shifts of at most 25 (σ* + W) (a generous count; any constant up to 150 would do). So the recursion of [8] §2.5 holds in the form b_h ≤ 8 b_(h−1) + 25 (σ* + W), whence
b_H ≤ 8^H · 4 S_max (W is at most S/(100·8^H)) ≤ 0.04 ℓ₀ by condition 2. That is less than |T|, so T has a rough
labelling. The top node asks the same less than its smallest branch, which has an unmarked end stretch. ∎

## 4. From rough to nodes

[15] §3 as it stands, with one count: an end stretch is now in at most three pieces anywhere in the tree, so
K < 3·2^H + 2·2^H, 8K + 2E + 20 ≤ 2^H (20 e + 70), and condition 4 with 400 e + 1500 gives μ ≥ 2^H (20 e + 75). The
upside-down row makes no new kind of end: S is pinned at its top and unused below, R_B pinned at one end and free at
its root. ∎

## 5. Where it stops

A junction of two junctions of two junctions (eight end stretches) as big side: its root-on-top places with room come
only from "below" rows of its own two halves, each of which has only the upper half of its places. Right way up and
upside down together then leave the stretch from about a quarter to three quarters. This is a limit of these rows, not a
proof that such a tree has no α-labelling. Also not treated: S itself a branch.

## 6. Checks

`sh src/lobster/longarms16/run.sh` (about 7 minutes). [`chain.py`](longarms16/chain.py) builds rough labellings by the
rows of §2 in exact fractions, matches edges to boundaries and re-checks halfway and (a)-(d) with [8]'s margins.

Share of places built, 300 random places each, the lowest S 1/40 and 1/400 of the biggest end stretch
([`scan.py`](longarms16/scan.py)):

| shape | S = X/40 | S = X/400 |
|---|---|---|
| one, two, three S above an end stretch | 288, 282, 278 | 300, 299, 296 |
| one, two S above (X, Y) | 300, 300 | 300, 300 |
| one, two S above ((X, Y), (X, Y)) | 297, 291 | 300, 299 |
| **control:** one S above eight stretches | 139 | 136 |

What is missed shrinks with S except in the control. **The order** ([`order.py`](longarms16/order.py), two S over (X, Y)):
upper = lower/8, 300 of 300; upper = lower, 19; upper = 4 × lower, 65.

**Real trees** ([`trees.py`](longarms16/trees.py), [`realize.cpp`](longarms6/realize.cpp), end stretches far below
condition 2): the upside-down row over ((X, Y), (X, Y)), 238,174 nodes, exact α-labelling tested from the definition;
two S above (X, Y), 170,863 nodes; a copy with two boundaries exchanged is not realized. No tree at the theorem's own sizes
(over 300 million nodes, as on page fifteen).

## Method and prior work

Kotzig 1973, Lemma 5, for stacking; Statement D (README §43.4) for the pieces; turning the big side upside down was
suggested in the helm's brief. Prior work as on [page six](LONG_ARMS_6.md#7-prior-work); no new search.
