# Can the tower in "large enough" be taken out? What the gap in degrees is used for (1 Jan 2027 UTC)

**The attempt ended at item 1, by the [brief](briefs/2027-01-01_no_gap_in_degrees.md)'s stop condition: the gap between hubs and the other nodes has four separate uses, and at least three need different repairs. No lemma replacing it is claimed.**
**What item 1 found: no node of middling degree is impossible by itself. The tower comes from the order in which constants are chosen, a circle "cutoff → supplies → allowed error → cutoff".** So no proof that a gap is *needed* was found either, and §4 says where I would break the circle.

Source: F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§2, 4, 13 to 16, read by one AI reader. None of its code was run; nothing is copied. Everything below is a reading or an argument in outline, **unrefereed**; no program was written. Background: [cutoff map](cutoff_map.md). None of this closes the gap between "large" and "all".

## 1. What goes wrong for a node of middling degree

Letters are the paper's: K₀ largest piece, L path length in the opening, δ allowed error, α₀ share of the opening, ω budget for sites (about δ²·α₀/L), ε budget for cuts.

A node of degree d can be handled in two ways. Suppose the nodes of degree about d have total degree s·n, so there are about s·n/d of them.

| way | what it asks | so |
|---|---|---|
| **site**: placed early, near the end of the line (§13.2) | the i-th site gets a local label up to about 5L³·i, and all must be below ω²·n | d ≥ about 5L³·s/ω² |
| **mobile**: placed at random inside a small piece (§§13.4, 14, 15) | pieces of order K₀ > d; cutting makes at most n/K₀ extra sites, with total degree at most d·n/K₀ ≤ ε·n | d ≤ ε·K₀ |

If K₀ is chosen after ω and above 5L³/(ω²·ε), the two ranges overlap and **every d fits at least one of them**. I looked for a step of §§14 to 16 that fails for a mobile node of large fixed degree and found none: errors are counted per edge, and a node being placed sees only its predecessor and at most one site. (Exceptions with a degree bound: the parity node and the nodes next to the opening, uses 2 and 4.)

**The failing inequality is therefore one between constants.** With cutoff D between the two kinds, the text needs

> D ≥ 5L³/ω², where ω depends on δ, δ on the supplies, and the supplies (how many windows, exchange nodes and opening paths there are) on D.

The text leaves the circle by taking D so that the nodes between a fixed bound and D have total degree at most a tiny share of n. *A tree where that is dear:* give J scales of degree, each far above the last, an equal share of the leaves. Every cutoff with a scale just below it leaves a share of about 1/J there. If 1/J is above the wanted share, one must move on to the next scale, and each scale must exceed everything computed from the one before. That is the tower. The example shows a cost of this *bookkeeping*; it is not a proof that the method must fail.

## 2. The separate uses

| | where | what the gap gives | what fails without it | repair of the same kind? |
|---|---|---|---|---|
| **1. Supplies** | §§13.1, 13.4, 14.2 | windows and exchange nodes chosen once, clear of all sites added later | their share may shrink with D, and δ must be far below that share | count them in a way that does not mention D |
| **2. Opening** | §§13.1, 13.3 | either each hub feeds many right-hand places, or hubs touch almost nothing and long branching paths exist | hubs feeding g places leave gaps in a share of about L³/g, so g must be above about L⁴; the path route must avoid everything within 2L+10 steps of a hub, so it needs the hubs' total share below about g^(−2L). Hubs in between fit neither | no: two routes must be made to meet |
| **3. Contacts at one site** | §15.1; also "one supplier or many" in §13.1 | sites with a fixed share of all contacts are treated in pairs (label with length), all others have a negligible share | the pairing makes tests shared by about a power of 1/λ objects (λ: smallest share treated in pairs); the next share must be far below that | no: a gap in *shares of contacts*, not in degrees |
| **4. Parity** | §§13.2, 13.4, 16 | nodes of even degree are either negligible, or one of fixed degree can be saved for the end | the saved node's degree may depend on ω, but δ is chosen after it | no: a small separate device |

Repairing 1 does nothing for 2 or 3, and the repair of 3 does nothing for 1. This is the brief's stop condition.

**One correction to the [cutoff map](cutoff_map.md), to be checked by a second reader.** It says that use 3 "repeats the pattern", a tower. As I read it, use 3 does not: K₀ is fixed before §15.1 and does not depend on λ. So the scales there can be powers, λ → λ^C (after a first λ exponentially small in K₀), and among about K₀/ω of them one has a total share that can be thrown away. That costs about two exponentials in K₀/ω. **The tower comes from uses 1 and 2 only** (4 follows them).

## 3. How others treat busy nodes

| who | split into kinds? | cost |
|---|---|---|
| [Montgomery, Pokrovskiy, Sudakov](https://arxiv.org/abs/2001.02665) (Ringel, every large tree) | yes: three cases (Lemma 3.5). Busy means at least δ^(−4) leaves, and the same δ sets every case | **no tower from the split:** it is pigeonhole with powers of one δ, and the paper says its constants depend on each other by powers (notation, start of §3). The split is by *leaves at a node*, with overlapping cases, and no gap is asked for |
| [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) (nearly graceful) | no: one random rule for all nodes, degree up to a constant times n/log n | no tower: explicit n₀, a few exponentials in 1/γ (Setup 9). The degree limit comes with the random rule's error bounds; it says nothing about busier nodes |
| ours, [Theorem V](proofs/vanishing_B.md) and [Theorem 15](proofs/unequal_B.md) | no: all degrees at most Δ | constants grow with Δ; no rule for hubs |

The lesson from the first row: split by a count that every tree satisfies, and let cases overlap. What does not carry over is their finish: it works round a circle with 2n+1 places for n+1 nodes, so it has room that a graceful labelling lacks.

## 4. A lead (outline only, not worked out)

To judge whether the repairs differ I had to sketch each. They are recorded so that the next attempt need not start again. **Every line is a guess until someone writes it out.**

1. **Supplies free of D.** Take away the leaves and look at the tree T′ of non-leaves, at least η·n nodes. At most 2n/d₀ nodes have degree above d₀. If at least s·n leaf parents have degree at most d₀, they are the windows. Otherwise T′ has few ends, hence few branch nodes, hence long bare paths, and these give path windows. Both s and d₀ depend on η alone. Exchange nodes: count branch nodes *by degree*, not by number. In the paper's Claim 14.1 the forest trade works for every mobile degree d ≥ 3 (its constant d²+d−8 is 4 at d = 3 and −2 at d = 2), so a mobile node of large degree can carry weight in proportion to its degree. This is the "smooth weight" the brief asked about.
2. **Opening.** Choose g, a power of L/δ, first. Let s′ be about g^(−3L′), L′ being the path length of the second route, chosen after g. If nodes of degree above g have total degree at least s′·n, use them as feeders: each has more than g neighbours *however small s′ is*, because the share is counted in degrees. Otherwise they can be avoided, and the path route works. *Weak point:* a feeder whose neighbours are all leaves leaves no spare neighbours for filling gaps. They must come from elsewhere, and how the first one is placed needs care.
3. **Contacts.** Powers as scales (§2). "One supplier or many" becomes two rounds: compute the constants for many suppliers; if one site then holds too large a share, start again with that share.
4. **Parity.** Keep two prepared labels, one even and one odd, for one even node, and choose at the end.

**If all four held,** the constants would be chosen in one direction, and n₀ would be a tower of *fixed* height, by my rough count between five and ten exponentials, in place of a height of about 1/ω. This is a guess, not a result. The next worst step would then be rows as long as a whole piece (K₀) in Lemma 2.1, as the cutoff map says.

**Suggestion:** if this is launched again, take item 2 alone first. It is the only one where I saw no clear route through all cases, and it decides whether the rest is worth writing.

## Words

| word | plain meaning | example |
|---|---|---|
| tower | 10^(10^(10^…)); its height is the number of tens | height 3: 10^(10^10) |
| hub, site | hub: a node with very many neighbours; site: any node placed early at a fixed number | the centre of a big star |
| mobile node | a node placed by the random rule, inside a small piece | a leaf parent with 5 leaves, far from hubs |
| middling degree | above every constant fixed so far, below the hubs | degree 1000 when constants are near 100 and hubs start at 10^6 |
| supply | a fixed share of n of nodes kept for a later purpose | n/50 leaf parents |
| window | a leaf with its parent, or 4 nodes in a row of degree 2, left open to the end | leaf 7 at parent 3 |
| exchange node | a node whose random number is shifted a little to even out the lengths | a branch node of degree 3 |
| opening | the part that uses up the longest lengths first | 0 joined to N, N−1, N−2, … |
| feeder (paper: supplier) | a busy node whose neighbours fill the opening | a hub at 0 with leaves at N, N−1, … |
| contact | an edge from a mobile node to a site | a leg's first edge at a spider's centre |
| share | part of n, as a fraction | 1/50 |
