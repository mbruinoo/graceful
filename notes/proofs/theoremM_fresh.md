# Theorem M: the fresh reader (2 January 2027 UTC)

**Verdict: passes.** I read [reader B's proof](theoremM_B.md) line by line and found no gap. Every tree with a node v that is no leaf is in the case list; the low spare, Lemma F and the block width hold. Nine places need a sentence or a constant put right ([§3](#3-what-to-put-right)); none touches the statement or a later step.

*Who and what.* An AI reader who had not worked on M. Taken as given, because Proved on their own pages: the [opening](opening_B.md), [supplies](supplies_B.md), [Lemma Q](contacts_B.md), [Lemmas R and P](reserve_B.md), the [middle case](middle_case_B.md), [Theorem N](theoremN_B.md), and the leaf peel. Each place quoted with a change was opened. *Not checked:* §7 of B's page (the size of n₀), which B calls a lead and which the theorem does not use. The helm sets the status word.

## 1. What I attacked, and what came out

### The free-shift lemma (§2)

Holds, for v on either end. The parity of N drops out as stated: v on the left because c₁ = 0, v on the right because N(N+1) is even. The ones among c₂, …, c_m come in pairs because c₁ = c_(m+1) = 0. The new node r is off the path, so it is not in W.

### The case list (§§4.1 to 4.3): is every tree in it?

Yes. The questions split without remainder:

| question | lines |
|---|---|
| f = v | nothing to place |
| v bad | 1 |
| d = 1 (also if f or the other neighbour is bad) | 2 |
| d ≥ 2, some neighbour of v bad (it may be the one towards f) | 3 |
| d = 2, no neighbour bad | 4 |
| d ≥ 3, no neighbour bad: a second neighbour that is no leaf / only leaves and deg w ≥ 3 / only leaves and deg w = 2 | 5A / 5B / 5C |

Inside each case I worked through the possible sets W by hand.

* *5B, d ≥ 4.* The subsets of {v, w, f} are ∅, {v}, {w}, {w, f} (U is even) and the four rows of the table. All eight are there.
* *5C, d ≥ 4.* The subsets of {v, w, u, f} that contain w: M is even for {w}, {w, u}, {w, u, f}, {w, v, u, f}; the other four are the table. All eight are there.
* *The last two rows of 5C:* ε1 if v has two leaves; then a bad child of u; d = 4; d ≥ 5 with deg u ≥ 3; deg u = 2 with a bad child of s; d = 5; d ≥ 6. Nothing is left over.

For all 32 starts I checked by hand the places, σ, that no high node is bad, and that no high node is next to f unless the edge is listed. The smallest cases named in the brief:

| case | answer |
|---|---|
| v next to a leaf | 2a to 2c, 5B, 5C; a leaf is never in W |
| v of degree 2, both neighbours of degree 2 | 5A with w, t ∈ W; or 4a, 4b |
| W = {v}; {v, f}; {v, w, f} | 2a (N is even); 2b or 2c; δ1, or 4a/4b |
| \|W\| ≥ 12 | the first start has at most 10 nodes, so a node of W is free. With y and x₁ there are 12; if these hold the last nodes of W, the slot of y or v₁ sets the parity (§3.3 says so) |
| saved-node lists | there good children may have degree 2; the first start of each case, with its spare, needs no more than that |

### The low spare (§3.3)

Holds. With u₁ on right v₁+X−a:

* its edge pays v₁+X, which is the place of slot v₁;
* slot v₁+X−a has place v₁+2X−a, and the first centre pays it from left 2X−a;
* that left number is free in all four kinds of start that use a low spare (2b; 4a and 4b; 4c; π1), at most 6, and below every later xᵢ;
* no prepaid place is that small.

One condition is used but not written: see item 2 of §3.

### When a spare must exist, and Lemma F (§4.4)

Holds. If f is not in case B1, its neighbours away from v are leaves or bad.

* *All leaves.* Then T_v contains all other nodes that are no leaves, so it is large.
* *A bad z, T_v large.* Lemma S gives the spare. In each line I checked that the spare named is there once T_v has more than 100 nodes that are no leaves; the exceptions are {t, v, w}, {t, v, w, u}, and T_v = {v, s} with s a leaf.
* *A bad z, T_v small, or f = v.* Lemma F changes the feeders. The new f′ is outside T_v, and the part of T−f′ with v still holds f, z and all but one of the neighbours of z. So it is large, and nothing is circular.

*The counts of Lemma F, redone.* (i) (0.49−0.02)µn/2 > 0.2µn. (ii) At least 0.49µn/g components. If half are good: 0.245−0.0625 > 1/8. If not: different busy nodes of total degree at least 0.24µn, at least 0.09µn usable neighbours, far above 43S. A cycle through z rules out every coincidence that is claimed away, also when f itself is one of the x.

### The block width (§6, row 7)

Holds, and B is right that ℓ must be in W₀.

* *Nothing twice.* The maps y → C₀−y and y → y+X carry the grid to itself. So number and length of a kept pair lie in one class, and all pairs at one number, or at one length, look at one draw. The intervals of the sites are disjoint.
* *Weight dropped.* Number and length miss each other, up to these maps, by at most max(80Λ′/λ, 13ℓ) ≤ 80ℓΛ′/λ. So the weight is at most about 2·80/1000 = 0.16 of νH.
* *Blocks in a class.* At most 2(M/X+2) ≤ 8.8/α+4 ≤ 20/α.
* *b and κ.* 2W₀·(20/α)·(1/λ)·b₀ is below 10⁶b₀ℓΛ′/(αλ²ν), and C₂κ(λ) = cλ^(K+2)/b² comes out exactly.
* *One draw for the number and the contact length of one node, at sites not listed.* Lemma Q leaves such rows out. Its cost N·b²κ needs only the bound on pair loads, and that is the share of the site, at most κ(λ). For two nodes of a piece (x on y, its child near M−y, which can be in the same class), the random shifts keep each pair load O(1/H), so the same count covers them.

### Rows 1 to 6 and 8 to 11

| row | my check |
|---|---|
| 1 | reflecting a move leaves each inner length (\|1−u−v\| does not change) and turns the contact of a high site into u → v. Reflected shares balance number by number |
| 2 | the pieces of the laws have slopes at most 32 and 8 with mass ≤ 1/8, so at most 5 in all; B uses 8. Jumps lie only at the borders, and these are row 3 |
| 3 | 4δ+36ω+3δ³ ≤ 5δ |
| 4 | **this is where "bad" is used.** For a high site the zone is z < a, and a is about Y, a share of n. An x there has its other edges at lengths M−2z, which are long. Loss at each length at most 11·µn·3/H ≤ 0.35δ. Low sites in A, B: 3 numbers, about 13 edges over all lengths. C: no bad node |
| 5 | a contact of length M−j has its number at a+j from an end. One mobile end and 2δr+C give 4δr+2C, below the 8δr+8C allowed |
| 6 | (1/λ_I+12)·ηλ_I/40000 < η/1900, and 1/600−1/1900 > 1/1000 |
| 8 | length minus number, or plus number, names the site: one low, one high |
| 9, 10, 11 | as stated. Evenness of single sites is used nowhere but in the sum over W |

### The order of choices and the closure (§§3.1, 3.2)

Holds. Start without f, and f, are at most two components, which gives 4(r−1) and 4j−2. The remainders −o, κ−o, κ, Λ′−κ are in disjoint ranges for κ = 10L+1. In route C: (i−1)+i edges downwards, 9i−2 exclusions, number at most (18j−19)Λ′.

### Route C (§5)

Holds. The way Q exists; U(h) ≤ 1.01τ+4·0.73τ < 4τ with τ = h/ℓ; a spare is always there in both cases ("out": ⌊0.6τ−0.05⌋ ≥ τ/4 from τ = 2−2/ℓ on; "in": 0.1ℓ−3 > 96Λ). The free shift ends at place 2ℓ, far below the first prepaid place.

### The first page

The leaf statement follows from the leaf peel. T′ has at least ηn nodes and enough leaves for the theorem with η/3. Joined with Theorem N, the sentence on all trees with at least ηn nodes that are no leaves follows.

## 2. My programs, and the older ones

[Folder](check_theoremM_fresh/), [`run.sh`](check_theoremM_fresh/run.sh), 3 minutes, one thread. Written from the page, before I opened any earlier program. **Observation**; the verdict does not rest on them.

| program | what it does | result |
|---|---|---|
| [`starts_fresh.py`](check_theoremM_fresh/starts_fresh.py) | the list as a set of questions, on real finite trees, with W and N read off the tree; a separate test sees only tree, marks and numbers | 1,349,994 cases, no failure and no tree without a line: all cores of 2 to 4 nodes (each core node with up to 2 further leaves, at most 2 bad), 1,100,000 random trees, and ways from v to f up to 7 edges with side branches. In 282,417 all of W is in the start. Each line occurs (rarest: ε7, 11 times; 2c, 16 times). In 11,734 a low spare is the only one |
| [`blocks_fresh.py`](check_theoremM_fresh/blocks_fresh.py) | row 7 in small: three sorts of site, one draw for each class | no number or length in two pairs; pairs available as often as asked; classes within the bound. *Control:* one draw for each block gives 23,338 clashes |
| [`slots_fresh.py`](check_theoremM_fresh/slots_fresh.py) | §3.3 as numbers and places, without a tree: L = 32, 900,000 places, two changes of feeder, prepaid places; jump numbers kept L apart, as the proof does | 30 runs (10 high spare, 10 with y, **10 low spare**): each place paid once, no number twice, ends filled, item 3 with C = 12 |
| [`twostars_fresh.py`](check_theoremM_fresh/twostars_fresh.py) | the exceptions of §1, all labellings, a+b ≤ 7 | as stated |

**Control by the older programs.** I ran [`parity_second.py`](../../src/glue/middle_repair/parity_second.py) (A, B2, B3) and [`starts.py`](../../src/glue/middle_zero/starts.py) after my own: 0 shapes without a start in every mode. This agrees with the list, which never failed.

*What mine do not show.* "Bad" is a mark on a node with 3 or 4 good children. In the first program the tree knows nothing of the later steps. The random selection and the finish were not run, and no graceful labelling was made. Lemma F and rows 1 to 6 and 8 to 11 were checked by hand only.

## 3. What to put right

None of these changes a statement.

| | where | now | put |
|---|---|---|---|
| 1 | §3.2, "its length is at most 4" | false if the spare x₁ is next to f (line M with d = 4, where the only child of u may be next to f) | the length is then v₁−j₀ ≤ 1.25L. It is still different from all others, which are at least 28L |
| 2 | §3.3, low spare | needed but not said: u₁ is not next to f. Otherwise the edge f–u₁ would pay the same place as the first centre | true in each start with a low spare: f already has its one neighbour in the start (v in 2b, w in 4, u in π1) |
| 3 | §3.3, "150S/g" | each feeder has more than g/2 usable neighbours, 40S in all: up to 80S/g+1 feeders, so about 161S/g sites. Route A: a little over 80S/ρ | the larger numbers. g₀ and ρ have far more room than that |
| 4 | §4.4, (ii) | "at least µn/(2g)" | 0.49µn/g, after the 202 left out; the later constants stand. If a new feeder has 3S usable neighbours, take it alone |
| 5 | §4.2, 4b; §4.3, 5Aa | σ leaves out t (4b) and r (5Aa) | say why: if t ∈ W then 4a is free; 5Aa is used only when W is {w, t} or {v, w, t} |
| 6 | §3.2, the extra node on local 0 in route C | "one node outside the start" | outside the start **and outside E**, so that it is not the node of W that sets the parity (t, for instance) |
| 7 | §5, placement | silent on X | X = λt is fixed first, as in the opening, and the last path is cut short by the fillers on the left. Otherwise the prepaid places, which depend on X, and the fillers would depend on each other |
| 8 | §3.3, item 3 | 5r/L+12 | the terms add to 5.03r/L+14. Against 2δr+12 this is enough for r ≥ L/2, and below L/2 an interval meets at most 11 used numbers |
| 9 | §4.1, 2c | no spare named | a child of c′, high |

## 4. Words

*Case list, start, spare, bad, low, high, prepaid, class:* as in B's [§2](theoremM_B.md#2-words) and row 7. *Example of a start:* v on 0, its neighbour w on N, f on 1, t on N−1, u on 2, with edges v–w, v–t, w–u of lengths N, N−1, N−2.
