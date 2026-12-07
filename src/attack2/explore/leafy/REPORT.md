<!-- Helper hand-back, saved verbatim by the coordinator. -->

Leaf step for leafy trees: report

I did not prove a leaf-insertion theorem for a leafy family such as "every non-leaf vertex has a leaf neighbour". Instead the code shows why the obvious mechanism for one (extra twin leaves, item 3) cannot do it. What is proved:
- **(a)** a complete insertion catalogue;
- **(c)** a sharp statement about which vertices can always take a new leaf;
- **(b)** a modest family that is not caterpillars: any buildable seed tree, plus any number of extra leaves on certain vertices, plus a caterpillar of any size grafted at its label-0 vertex.

The leafy statements are strong Observations up to n = 17, and one is stated as Conjecture L. Nothing was committed. Everything is in `/home/user/graceful/src/attack2/explore/leafy/`, and `run.sh` there rebuilds every output.

### Findings

**1. Insertion catalogue (Lemma IC). Proved, awaiting referees.**
Take a placement with labels `0..m`. Call "gap g" the slot between old labels `g−1` and `g`, for `g = 0..m+1`. A new leaf can be put at gap g if and only if the brackets crossing that gap are exactly the lengths `{r, …, m}` for some r (take `r = m+1` when nothing crosses).
- Then r is forced, and the new bracket has length r.
- The new leaf hangs on old label `g−r` (if `g−r ≥ 0`) or on old label `g+r−1` (if `g+r−1 ≤ m`). So there are at most two insertions per gap, and nothing else.
- (i) **Always available:** gap `m+1` (new top label, joined to 0) and gap 0 (new label 0, joined to the old top).
- (ii) **r = 1 is usable exactly when the placement is an α-labelling** (Rosa's α-valuation, Classical), at the gap after the critical label k. The new point goes inside bracket 1 and hangs on either end of it.
- (iii) **Every gap is usable exactly when the brackets form a nested chain** (each bracket inside the next longer one). This holds exactly when the placement was built from one bracket by end insertions alone. There are `2^(m−1)` such placements and their trees are exactly the caterpillars. That caterpillars are graceful is Classical (Rosa 1967); here it is the base case, and every leaf in these placements is removable.

*Proof, in steps.*
1. Insert the new point at gap g. A bracket gains one unit of length exactly when it crosses the gap.
2. By Lemma LR, the new leaf is removable afterwards exactly when the brackets passing over it are the ones longer than its own. Read backwards, that says the crossing set is `{r..m}` and those brackets become `{r+1..m+1}`.
3. The new bracket has length r and one end at the new point, so its other end is `g−r` or `g+r` in new labels, which is old `g+r−1`.
4. (ii): r = 1 means all m brackets cross one gap, which is the definition of an α-labelling.
5. (iii), forward: if bracket L crosses gap g, the crossing set of g is an upper interval only if bracket L+1 crosses g too. So "every gap usable" means each bracket's gaps lie inside the next bracket's gaps, i.e. a nested chain.
6. (iii), backward: in a nested chain the label outside bracket m−1 touches only bracket m. So it is a removable leaf, and removing it undoes an end insertion.
7. Caterpillars: keep the invariant "all non-leaves lie on a path that ends with the edge 0–m, and the path's last vertex is a leaf". Each end insertion keeps it.
8. Every caterpillar arises: with spine `v0…vk`, attach `v_i`'s leaves and then `v_{i+1}` by end insertions on the side opposite `v_i`.

*Worked example* (`examples.out`). Edges 1–2, 1–3, 0–3 (path 2–1–3–0, lengths 1, 2, 3). The catalogue:

| Gap | Length r | Leaf hangs on (old label) |
|---|---|---|
| 0 | 4 | 3 |
| 1 | 3 | 3 (twin of leaf 0) |
| 2 | 1 (α gap, k = 1) | 1 or 2 |
| 3 | 2 | 1 |
| 4 | 4 | 0 |

**2. Stability lemma (ST) and gap persistence (GP). Proved, awaiting referees.**
Insert a leaf whose new bracket has length s.
- **ST:** a removable leaf v with bracket length r stays removable if and only if (the new bracket passes over v) is the same truth value as (r < s). In words: the new bracket lies on the correct side of v.
- **GP:** a gap that was usable with r stays usable if and only if neither of these holds: (s < r and the new bracket crosses the gap), or (s > r and it does not).
- **End insertions** therefore keep every removable leaf that is not at label 0 or m, and every usable interior gap, with the same receiving vertex.

*Proof, in steps.* The lengths ≥ s are exactly the brackets crossing the new point, and they grow by one.
1. If r ≥ s, v's own bracket crosses the new point and grows to r+1. Its over-set becomes `{r+2..m+1}`, so the new bracket must not pass over v.
2. If r < s, the over-set becomes `{r+1..s−1} ∪ {s+1..m+1}`, so the new bracket must fill in s by passing over v.
3. GP is the same bookkeeping applied to the crossing set `{r..m}`. (This first statement of ST was wrong and the code caught it; the version above is the corrected one.)

**3. Twin lemma. Proved, awaiting referees.**
If ℓ is a removable leaf of u with length r, a twin of ℓ can be inserted at the gap next to ℓ on u's side.
- The insertion has length r. Afterwards both twins are removable, and every previously removable leaf is still removable.
- *Proof:* the crossing set there is (brackets over ℓ) ∪ {ℓ's own bracket} = `{r..m}`. The new bracket covers the same leaves as ℓ's bracket, so ST holds for every v.

**4. Receivers (item c). Proved, awaiting referees, and sharp.**
In every placement, three kinds of vertex can always receive a new leaf: label 0, label m, and every vertex that has a removable leaf as a neighbour. The proof is 1(i) plus the twin lemma.

No other natural class always can. The smallest buildable counterexamples (`examples.out`):

| Class | Smallest n | Placement | Vertex that cannot receive |
|---|---|---|---|
| Removable leaf | 4 | edges 0–1, 0–2, 0–3 | 2 |
| Other leaf | 5 | edges 0–1, 2–4, 0–3, 0–4 | 3 |
| Neighbour of 0 or m | 6 | edges 3–4, 0–2, 1–4, 0–4, 0–5 | 4 |
| Other internal vertex | 6 | edges 1–2, 3–5, 1–4, 0–4, 0–5 | 1 |

*Observation* (all buildable placements, n ≤ 13, `recv.out`): the guaranteed classes received a leaf in 100% of cases. The other classes did so in 14–49% of cases at n = 13.

**5. Theorem G (graft plus extra leaves). Proved, awaiting referees.**
Let P be a buildable placement of a tree K. Let z be the vertex at label 0, and W(P) the vertices that have a removable leaf. Then the following tree is buildable: K, plus any number of extra leaves at vertices of W(P), plus any caterpillar attached at z with z as the first vertex of its spine.
- *Proof:* add the twins first; they use interior gaps, so z stays at label 0. Then grow the caterpillar by end insertions, as in 1(iii).
- The family is beyond caterpillars: W(P) does not always lie on one path. This first happens at n = 9 (`wpath.out`).
- *Worked example* (`graft_example.out`). Seed: edges 4–5, 1–3, 2–5, 2–6, 2–7, 1–7, 0–7, 0–8, with W = {0, 1, 2}. Steps: a twin at 2 (gap 6), a twin at 1 (gap 3), a top insertion, a bottom insertion, a top insertion. Every intermediate placement is buildable and none is a caterpillar.
- Which vertices can serve as z: 1,493 of 1,842 vertex types at n = 11 (`ends.out`).
- This is honestly modest. It is close in spirit to classical gluing results; the literature was not searched for it.

**6. Leafy families (coarse to dense scan, all trees, n ≤ 17).** Files: `scan2.out`, `scan4.out`, `scan5.out`.
- **Observation (n ≤ 17):** every tree with at most two non-leaf vertices that lack a leaf neighbour is buildable. That is 15,897 trees at n = 17.
- **Fails:** with three such vertices. Smallest counterexample: the spider with legs 4, 2, 2, 2, 2 at n = 13.
- **Observation (n ≤ 17):** every tree with at most two vertices of degree 2 is buildable. **Fails** with three, first at n = 17: edges 0–9, 0–16, 1–0, 1–2, 2–3, 2–6, 3–4, 3–5, 6–7, 6–8, 9–10, 9–15, 10–11, 10–13, 11–12, 13–14.
- **Fails:** "leaves ≥ non-leaf vertices". Smallest: n = 16, 11 trees, for example edges 0–7, 1–0, 1–2, 2–3, 2–4, 2–5, 2–6, 7–8, 7–10, 7–12, 7–14, 8–9, 10–11, 12–13, 14–15.
- **Fails:** lobsters (first at n = 12), diameter ≤ 6 (first at n = 13), and lobsters with no pendant 2-path (first at n = 16).
- **Conjecture L:** every tree in which each non-leaf vertex has a leaf neighbour is buildable. Evidence: 82, 140, 269, 486, 939, 1,765 trees at n = 12…17, none failing.

**7. Dead ends (kept).**
- **Twin extension cannot prove L.** Call a buildable placement "fully twinnable" if every vertex that has a leaf has a removable one. *Observation* (n ≤ 15, `ft.out`): the trees with such a placement are exactly the caterpillars (2,080 at n = 15). **Conjecture:** this holds for all n. So adding twin leaves alone cannot reach the leafy family.
- **Placements where every leaf is removable:** only 4 such placements of trees that are not caterpillars at n = 9, and 28 at n = 10. Of the four at n = 9, the two listed in the scan are not buildable (the other two were not checked).
- **Corona by doubling** (label x goes to 2x, its new leaf to `2(m0−x)+1`): graceful, but buildable for only 1 placement per n, for n = 2…9 (`double.out`).
- **Corona leaves inserted from a placement q of the inner tree:** some q works for every inner tree on up to 8 vertices, but not every q (98 of 164 at 7 vertices). Only the path admits a corona with every leaf removable.
- **"Non-guaranteed" insertions:** counting insertions that do not hang on a guaranteed receiver, the trees needing none are 2,074 of 3,159 at n = 14 (`cost.out`), more than the caterpillars. The extra trees come from uncontrolled insertions onto guaranteed vertices, so there is no clean statement.

### Checks
- **Lemma checks:** `./checkc 3 13` covers every tree placement for n ≤ 13 (8,733,628 at n = 13) and tests IC (by brute force over every new position and neighbour), END, CH, AL, ST, GP and the receivers statement. Zero failures at every n; 55,277,470 ST cases and 231,797,238 GP cases at n = 13. Nested chains number exactly `2^(m−1)`.
- **Independent Python check:** `check.py 10` gives identical counts. It also confirms that every caterpillar on n ≤ 10 vertices comes from a chain.
- **Twin lemma:** `./ft 15` checked 2,069,476 cases on buildable placements, 0 failures.
- **Catalogue cross-check:** forward generation by the catalogue (`./grow 17`) reproduces the counts from the earlier unitstep run, which used removal instead: 694, 21,580, 69,270, 221,404 buildable placements and 547, 1,290, 3,122 shapes. New counts: 714,664 / 2,299,018 / 7,447,818 placements and 7,628 / 18,969 / 47,631 shapes at n = 15, 16, 17. That means 113, 351 and 998 trees have no buildable placement.

### Literature
Rosa 1967 (caterpillars, α-valuations) is Classical. A twin insertion looks like a one-leaf case of the Hrnčiar–Haviar transfers, but I did not confirm this. Two quick web searches found no theorem for "every non-leaf vertex adjacent to a leaf". One search snippet attributes "G graceful ⇒ G⊙H graceful" to Barrientos for corona graphs; I did not verify it. None of the statements above is claimed new.

### Files
All in `/home/user/graceful/src/attack2/explore/leafy/`:
- Expectations, written before the scan: `EXPECTED.txt`. My expectations were wrong in two places: "leaves ≥ non-leaf vertices" fails at 16, and twin extension does not reach the leafy family.
- Code: `grow.cpp`, `checkc.cpp`, `check.py`, `ft.cpp`, `recv.cpp`, `wpath.cpp`, `ends.cpp`, `cost.cpp`, `scan2.py`, `scan4.py`, `scan5.py`, `corona.py`, `corona2.py`, `alr.py`, `alrshape.py`, `alrlist.py`, `double.py`, `examples.py`, `graft_example.py`, `wlist.py`, and `run.sh` to rebuild everything.
- Outputs: the `*.out` files, plus `g<n>_shapes.txt`, `ft<n>.txt`, `c<n>_cost.txt` and `missing<n>.txt` (the unbuildable trees for n = 12…17).
- The compiled binaries are in the directory too and should not be committed.
