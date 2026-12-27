# Map of the claim "every sufficiently large tree is graceful" (27 Dec 2026)

**One of the four cases has a chain I could follow to the end: bounded skeleton
(Lemma 5, Appendices B.3 and F). The other three do not.** "Do not" describes
this reading, not the truth of the claim: no error was found, and no verdict on
the theorem is given here.

If Lemma 5 holds, each skeleton has only finitely many non-graceful trees; so for
each k, all but finitely many trees with at most k leaves are graceful (spiders
with k legs among them), with no bound given on the exceptions. Prior literature
for that statement was not searched in this unit.

| case | first link that is not on the page | kind |
|---|---|---|
| 1. bounded skeleton | none | |
| 2. positive leaf density | Theorem 8, App. I.4 "Average levels" (I.1–I.3 read, not checked) | asserted |
| 3. long chains, spread-out degrees | Lemma 2's packet path lists (App. "automatic midpoint ports"); after them App. A.2 has no numbered statement | not worked through by me; then no statement to check |
| 4. long chains, huge hubs | the same lists; after them App. A.1 has no numbered statement | the same |

Source: A. Younso, [hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4),
13 Dec 2026, 79 pp., not peer reviewed; the host marks it AI-generated and p. 79
says no human checked it. Read by AI models only: an earlier Claude reader
([papers_read_8](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_8.md))
and, for this map, one Claude session. Brief:
[2026-12-27_large_trees_claim_map](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/briefs/2026-12-27_large_trees_claim_map.md).

## 1. Version

* The host lists one version, v4; a v5 address returns "not found". The PDF has
  79 pages and prints "revision 1.5 · 13 December 2026", the revision read before.
  So A.3, A.4, C.4 and D.2 are unchanged: A.3 has only §3, A.4 §§2–3, C.4 §§2, 4,
  and D.2 compresses "Local Sections 1–3" into two sentences.
* The host also offers the TeX source (36 files). I found nothing in it beyond
  the PDF: no commented-out text, no code, none of the four Lean files it names.
* The "ranked degree limits" classification that A.1 cites as D.2 §3 is not in
  D.2. Its content (the list of large sites, the omitted middle tail, individual
  degrees o(H)) is stated straight afterwards in A.1 §3 and in §4.1 "Slot pairs",
  so I do not see it carrying weight.
* **Correction to the earlier notes:** A.3's "the cut capacity is checked in
  Section 5" is not dangling. It is the paper's main §5, which has that bound.
  A script over the appendix references found none pointing to an absent section
  number.

## 2. The dependency chains

Statuses: **on the page** (complete argument, followed), **asserted**,
**missing**, **checked by us**, and, added here so as not to mislabel,
**not worked through** (text is there; I did not verify it).

**Common to all: Proposition 1** (the split into four cases). On the page:
2m ≥ f + 3(m+1−f) gives m ≤ 2f − 3, then a diagonal subsequence.

### Case 1: bounded skeleton

| link | status |
|---|---|
| B.3: endpoint path orders, seeds with tails, merging two alpha labellings | on the page; checked by us by program |
| F (Lemma 5): start tree, local path operation, preparation, returning paths, five-strand switch | on the page; identities checked by hand, constructions by program |

Program: [lemma5.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/claimmap/lemma5.py),
written from the printed description.

What passed (constants shrunk so it fits in memory; the paper's are far larger):

* 22,426 path orders (b below 150); the five-strand switch; 3,000 random trials
  of the local path operation; 140 runs of the returning paths;
* four start trees built by merging, up to 6,286,013 nodes, each an alpha
  labelling;
* one end-to-end run of preparation plus returning paths from a spider on 28
  nodes: graceful on 17,884,816 nodes, chain lengths as the accounting predicts.

The switch cannot occur inside a run with the small stride used (3), so it was
tested on its own, and the final length bookkeeping (hitting the given chain
lengths exactly) is not program-tested.

The deciding steps I checked by hand: the exchange's widths and ranks; the local
operation's exits; the preparation congruences; the total
W = 2a² + Σ lⱼwⱼ of the returning paths; the parity of W; and the capacity
count at each group boundary (six groups of ⌊w₀/3⌋ against a deficit of at
most 3w₀/2).

### Case 2: leaf density at least η

| link | status |
|---|---|
| Lemma 6 (App. G): weighted rounding by a semi-random matching | on the page; constants not re-derived |
| D.3 §5: the robust reserve graph | on the page |
| Lemma 7 (App. H): exact completion with one leaf per parent | on the page in structure; the fractional mass identity checked, concentration estimates not re-derived |
| Lemma 9 | on the page |
| **Theorem 8 (App. I)**: linearly many leaf parents | **asserted at I.4** |
| Lemma 10 (App. J), Theorem 11 (K), L, Lemma 12 (M), Theorem 13 (N), Theorem 14 and Cor. 15 (O), Theorem 16 (P) | not worked through, except Lemma 10's three moves (checked before in [leg3](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/leg3)) and tested below |

The first link not on the page, quoted (I.4):

> "For J ≤ s ≤ m the shortfall on J ≤ h ≤ s is at most
> O(b + 1/l + Tmax/n)s + O((ω+θα)n) + o(n) plus arbitrarily small multiples of
> δn. Indeed for h ≥ 32T use the interior bounds counting all but O(bn) of the
> core edges. …"

This is exactly the input Lemma 7 needs (the leftover lengths differ from the
reserved random set by at most 5ρs at every depth s ≥ J). **To be supplied:** for
each placement family (bulk, biased copies, distinguished, end family, small
intervals), an upper and lower bound on the number of lengths it uses at each
deficit, with its error term, and then their sum.

### Cases 3 and 4: long chains

| link | status |
|---|---|
| B.3 merging | as in case 1 |
| B.2 §§1–4: prescribing residues on an alpha extension | on the page (tip identity checked) |
| B.1, A.4: choosing the start along a chain | on the page as far as read; the gap condition A.4 §2 uses is argued in B.1 §2 |
| Lemma 2: joining the two length ranges | tip algebra and worked example checked; **its packet inventories rest on the path lists of "automatic midpoint ports", not worked through** |
| Lemma 3: compensating singletons | on the page |
| Lemma 4: simultaneous rounding | on the page in form, read; estimates not re-derived |
| A.2 (case 3) or A.1 (case 4): the placements that must satisfy Lemma 4 | **no numbered statement**; not worked through |
| §5, D.3, E | not worked through |

The first point where a reader cannot tick a box is the sentence in Lemma 2's
proof, "The path constructions in that appendix realize these inventories." The
appendix is explicit (about 18 kB of vertex lists and sum ranges), so this is
work to be done, not a visible hole; its lists can be tested by program. The
first structural obstacle is later: A.1 and A.2 are running instructions
("Choose…", "Reserve…", "Use…") with about fifteen constants fixed in sequence,
no table of them, and no statement of what the section delivers. **To be
supplied:** for each, a numbered lemma listing the hypotheses, the order of the
constants, and the conclusions Lemma 4 and §5 take from it.

On the earlier reader's worry that Lemma 4 conditions on an outcome and then
applies Lemma 6: after the trials are frozen the instance is a fixed fractional
matching with uniform bounds, and Lemma 6 applies to any such instance. I see no
problem in that step.

## 3. How leaves are used (positive leaf density, Apps. H–P)

**Set aside first, place second, finish exactly last.**

*What is labelled first.* Not the whole tree: a core, the tree with one leaf
removed from each of about qn different parents (q small). The core is placed by
bounded random placements and the rounding lemma, so labels and lengths are used
almost evenly. The longest lengths are hard to hit at random; they are covered
separately by placements at the two ends and repair edges.

*What is kept back.* Before anything is placed, numbers are coloured at random: a
set for the parents, a set P of numbers kept for the leaf nodes, and a set D of
lengths kept for the leaf edges. D is tilted slightly towards long lengths,
because long lengths are the ones the core tends to leave over.

*What the reserve has to absorb.* After the core, three equal-sized collections
remain: the parents' numbers A, the unused numbers P, the missing lengths D. The
job is to sort them into triples (a, y, |a − y|): parent a gets a leaf numbered y
on an edge of that length. The core has used the reserved sets only slightly
(at most 5ρs differences at each depth s), so A, P, D still look random. Lemma 7
first finds a fractional solution (weights on triples), corrects it by small
switches, and rounds it. What is still left over goes into a second, small
reserve wired as a robust graph (after Montgomery) that can swallow any leftover
of a fixed size in each parity class.

*Where exactness comes from.* From that reserve plus switches: a switch is five
objects that tile with either of two terminals (a pivot number and the two
midpoints), so one can trade which number is consumed. Parity is the one
obstruction: ΣA + ΣP + ΣD must be even, which holds exactly when
Σ (1 + deg v)·g(v) over placed nodes is even, and one reserved node fixes it.

*When the leaves sit on few parents* the method changes: **the node numbered 0
takes every leftover number** (a leaf at 0 numbered y has length y, so it is
free). So one big pile of leaves finishes the labelling exactly, and the work is
only to make every other leftover number equal a leftover length:

* one pile of linear size (Theorem 13): other demands are paired by an ordered
  packing, rows xᵢ and h − xᵢ₋₁, which telescopes;
* many parents with at most n^(1−κ) leaves each (Theorem 14): reflection paths
  yᵢ = 2aᵢ − yᵢ₋₁ of length 2⌊2/κ⌋ + 2;
* few very large piles (Theorem 16): put them near the two ends, pay corrections
  at many small sites with reserved triples and cycles, and give the rest to the
  largest pile at 0. Every loss there must be n^(o(1)), not just o(n).

*For our attack on adding small pieces:* the two ideas that travel are (i) keep
random-looking reserves of numbers and lengths untouched while placing the rest,
and (ii) a sink node whose leaves absorb every number that matches its length.
Neither works one leaf at a time: both need many leaves, and the sizes are
enormous. Measured by the smallest piece handled, nothing here removes a bounded
piece from a tree of ordinary size.

## 4. Testable statements on trees of 20 to 60 nodes

| statement | testable at this size? |
|---|---|
| Lemma 10: every rooted tree on s nodes has a signed consistent labelling within ±512s | yes, **tested** |
| App. J, last two-site case: explicit labelling of a two-edge path with leaves at both ends | yes, **tested** (easy) |
| App. J, other cases (adjacent, distance two, distance at least three) | yes, more code; not done. The length identities of the distance-two and distance-three openings were checked by hand |
| Theorem 11: span at most 2³¹²·s | a test would say nothing |
| Theorem 13's packing | no: it needs fP − D′ ≥ 10000K⁵(B+S+L), at least 640,000 |
| Lemma 7, Lemma 9, Theorems 8, 14, 16 | no claim at small size |

[lemma10.py](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/claimmap/lemma10.py)
(`python3 lemma10.py`):

* Lemma 10's printed greedy rule, run on 1,640 trees (41 sizes, 20–60 nodes, 8
  shapes, 5 each): all pass with the paper's constant; all still pass with it cut
  by 8 (labels within ±64s); at cut 16, 49 trees run out of choices.
* Two-edge path with leaves at both ends: graceful for all 1,711 splits up to 60
  nodes.

Both are tests of small constructive pieces. They say nothing about Theorem 8.

## 5. The two related claims, from our notes

* [B. Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069): claims that any
  tree H on n nodes with leaves added so that there are at least 10¹⁵⁰⁰n edges is
  graceful, with Lean code. [We read parts](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_6_liu.md);
  nothing of the proof or the code was checked by us.
* Dumas, aiXiv 2612.03218: claims all but an e^(−cn) proportion of trees are
  0-rotatable. [Read](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_7.md);
  neither the proof nor its Lean project was checked by us.

## 6. Would an Opus referee be well spent?

**Yes, on Lemma 5 together with B.3, and on nothing else yet.** It is short,
deterministic, self-contained, program-testable, and it would settle every fixed
skeleton up to finitely many exceptions. Give it the paper's pages and ask it to
attack the two things a program at shrunken constants cannot: the final length
accounting of the returning paths, and the order of constants for skeletons with
more edges and longer chains. A referee on Lemma 4 would not complete any chain.
The cheapest next step for cases 3 and 4 is a program test of the packet path
lists, which needs no referee.

## Words

| word | meaning | example |
|---|---|---|
| skeleton | the tree with its nodes of degree 2 smoothed away | a spider with 3 legs has skeleton a star with 3 edges |
| chain | the path that one skeleton edge stands for | a leg |
| alpha labelling | graceful, with every edge joining a number below a cut to one above it | a path numbered 0, 3, 1, 2 |
| reserve | numbers or lengths deliberately left unused until the end | set P above |
| pile | the leaves hanging at one node | |
| deficit | how far a length is below the largest length | the largest length has deficit 0 |
