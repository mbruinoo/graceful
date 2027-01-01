# Referee A on the supplies (1 Jan 2027 UTC)

**Verdict. Lemma 2 passes as written. Lemma 1 passes after three small repairs to its constants and wording. It is not, word for word, assumption 1 of the opening: it gives exchange nodes a fixed share of the *edges*, not of the nodes, and no degree bound fixed before g. That is enough for the exchange, so assumption 1 should be restated. One sentence of [opening, version 2](../../../notes/proofs/opening_v2.md) §7 must also change, or it can throw away every exchange node. The table in §4 of [supplies](../../../notes/proofs/supplies.md) misses one place, which the proof already handles but the lemma does not state.** No repair makes an early constant depend on a later one.

One AI reader, one pass; not a reader B. Folz's [paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf) §§13 to 16 read, nothing of his run or copied; his Lemmas 2.1 and 4.2 taken as stated. Not judged: contacts, and the height in §5.

## To repair

| | where | what is wrong | repair |
|---|---|---|---|
| R1 | opening v2 §7, "So are windows and exchange nodes next to a ball" | can remove **all** of 𝒞 (example below) | drop only the *windows* next to a ball; exchange nodes next to a ball stay |
| R2 | opening v2 §8, assumption 1 | asks for a fixed share of n and a degree bound fixed before g, for exchange nodes too | restate (wording in step 4) |
| R3 | Lemma 1, windows: "at most λ are sites, removed or next to removed nodes" | a removed node of degree d, alone, spoils itself and its d neighbours: d+1, counted as d. With d = 2 it is 1.5λ. Then 0.025−0.00625−0.015 leaves 0.0019ηn windows after the colouring and 0.0009ηn after the coins, not ηn/600 | ask for losses at most **ηn/200**: 0.0056ηn and 0.0027ηn. Nothing else changes |
| R4 | Lemma 1, statement on 𝓛 | "ηn/10 leaves not next to the windows" together with "at least ηn/600 windows" is not proved: those windows may have up to d₀ηn/600 > n/2 leaves. The proof's last sentence says so, the statement does not | add: *for any choice of at most η²n/6400 of these windows*. They take at most ηn/20 leaves; 0.24−0.05 > 0.1 is left. τ is far smaller anyway |
| R5 | Lemma 1, path windows | the two nodes just outside a window must have degree 2 as well (step 2, first row). The proof gives it (middle 4 of 6), the lemma does not say it | add it to the statement |
| R6 | inequality (a) | false if there is no site and nothing removed (a bare path: ML = 2, right side 0) | add 2 on the right, or ask for one site |

**Example for R1.** Hubs of one degree D with g < D ≤ D\*, each with D−1 leaves and one bare path of about D nodes to the next hub. About half the nodes are leaves. Route B applies for large g. Apart from a few feeders all hubs are mobile, and they are the only mobile nodes with d ≥ 3; so type I, and 𝒞 consists of hubs. There are about n/(2D) of them. The opening chooses 4S ≥ 2αn centres *in any order*. D may be as large as D\* = 2/θ′, and θ′ is far below α, so there are far more centres than hubs. A centre at distance 3 from every hub is allowed (the hub is busy, so step 4 of §4.1 does not discard it), and its ball touches the hub. Then every node of 𝒞 is next to a ball. The count "at most gC(g)S of them" is right, but each can carry D\* edges, and D\*·gC(g)S is not small against n.

*Why keeping them is harmless.* The edge from x to the ball node is not counted in d(x). The ball node is unplaced when x is placed, so x does not see it. Later the ball node sees x as one of its at most g neighbours (step 3 of the finish), whatever number x has.

## Step 1. Lemma 2

*Order:* I had the three moves and a glimpse of our table on the screen when I read the statement; the derivation below is my own, from the density of t only.

| item | result |
|---|---|
| ten entries of the move table | right. Exact fractions at 1001 lengths, from a change of variables ([`moves.py`](work_supplies_A/moves.py)); by hand for U and V |
| recipes I, III, II (d ≤ 9), II (d ≥ 10) | right by hand for every d. G cancels, κ as stated, mass bounds as stated. Type I has equality at d = 3 (12), III at d = 1 (leaf mass 16) |
| gain spread evenly over every length | yes, not only in total: entry by entry the gain is a multiple of F *as a function of x*. Checked at single lengths for d ≤ 60, 1000, 10⁶ |
| every number evenly used | yes, number by number: first and second role of a move carry equal mass for each x separately, so also after mixing degrees |
| V at x in both roles | harmless. The two roles leave numbers below 3/4 and below 1/4; where both occur their densities add up to less than 1, so both fit; and the neighbours keep 1−u in both. Alone it does not change the law of x at all, only how x goes with its neighbours; that is where the gain comes from |
| equal mass µ, all degrees together | right: µw/12 ≤ s₀. Masses in the Corollary right (1.92·10⁸ τ/η³ at x, 51200 τ/η² at a leaf) |
| one changed end per edge | right; two leaves of 𝓛 at one parent, or x and a leaf in one piece, do no harm |

*On a real tree* ([`law.py`](work_supplies_A/law.py)): one tree per type, degrees 3 to 300 (I), 1 to 300 (III), 2 to 300 (II) at once, 8 edges at windows. Each edge's law is computed from the numbers the tree gives its two ends. In each of 20 cells of length the sum over all touched edges is off by at most 0.023 edges of 8 (wanted corrections: up to 7.6); the numbers at x and the leaves by at most 0.002. These are averages; no graceful labelling was made.

## Step 2. The table of other places

| place in Folz | degree used? | view |
|---|---|---|
| **§14.5, missing in the table:** a node near path windows | his path windows occur only when every mobile node has at most 2 mobile neighbours. In ours they may sit beside hubs. Window ends are placed *first*; a node next to k of them would see k placed nodes and change with chance O(kδ), and k up to D\* would be fatal, as D\* comes after δ | handled by R5: the outer neighbour has degree 2 and sees at most 2 |
| §14.5, other nodes | sees its predecessor and at most one site, whatever its degree; each edge charged once | no loss |
| §14.3 rounding | Σµd(x) ≤ 12s₀ | O(1) per interval, right |
| §14.3, §15.1: numbers at a node within 1+O(τ) | becomes 1+O(τ/η³) | fits: τ after χ and the share without contact |
| §14.2, §14.4: degree of a window parent | d₀ = 320/η, before τ | right |
| D\*² against R (§15, equal numbers inside a piece) | chance at most D\*²/(R+1) for one x; over all pieces at most a constant (of K₀, ω) in total weight, against H | right; D\* and K₀ are fixed before n |
| K₀ against D\* | K₀ > D\* is **not needed**: a node whose piece would be too large is cut. Needed is only K₀ > K₁ and n/K₀ small | harmless |
| §15.1 listed sites | "only leaves have contacts" in his path case is used for the number and length differing by a bounded amount, which holds for any node | right |
| §15.3, §16 lists, regrowing | predecessor, one site, one node of D or a ball: at most 3 | right, by opening v2 §7 |
| number of exchange nodes of *one* degree | only in Claim 14.1 and "spread evenly" (§14.3) | replaced by Lemma 2 |
| §16, parity | with path windows the open nodes at the end have degree 2, so a saved *leaf* is enough, as in his path case | so assumption 3 of the opening seems to be needed for leaf windows only. A remark, not checked further |

I found no error term that has D\* against δ or ω.

## Step 3. Lemma 1

| item | result |
|---|---|
| (a) | right up to R6 |
| (b) | right. Contacts beyond the first: fewer than the sites, since pieces and sites form a forest. Each piece with one contact has a second end, which is a leaf unless it touches a removed node |
| small pieces | single nodes have d = 0 and enter neither inequality; a piece of two nodes is fine |
| two cases, nodes without contact | right (0.95ηn, in fact) |
| leaf windows | R3; a parent whose only leaf is itself a site is covered, each site spoils at most one parent |
| path windows | right: fewer than ηn/20 paths, more than 0.11ηn blocks |
| windows, 𝒞 and 𝓛 kept apart | right; coins as stated. 𝓛 see R4 |
| Chebyshev | right: variances at most a constant times D\*n; D\* fixed, n after it. So n must be large in terms of D\*, the shares not |

*Program* ([`count.py`](work_supplies_A/count.py)), own code: 500 trees of 20000 to about 120000 nodes, four shapes, sites with forced ones, removed nodes single and in groups; 437 of them with losses at most ηn/100. In the 437, all three types and both kinds of window occur. Both inequalities (with the 2 of R6), with 3 times the losses and not 4 as in the author's test, hold in all 500. Separation, neighbours of windows, outer degree 2: no failure. Windows at least 3 times the bound; mean weight of 𝒞 at least 1.9 times (seed 2, 300 trees). The coins themselves sometimes gave an empty 𝒞: n is far too small there for Chebyshev. "Spoiled" nodes came to 2.00 times the losses in one tree (R3). **Observation** only.

## Step 4. Fit with opening v2 §8, assumption 1

| asked | given by Lemma 1 |
|---|---|
| windows a fixed share of n, degree bound fixed before g | yes: ηn/600, d₀ = 320/η |
| exchange *nodes* a fixed share of n | **no**: only Σd(x) ≥ η²n/50000; the nodes may be as few as about η²n/(50000·D\*) |
| their degree bound fixed before g | **no**: up to D\*, chosen last. Lemma 2 makes it unnecessary |
| mobile nodes of every degree up to D\* | yes |
| still so after removing what is next to balls and fed components | yes, for windows: counted inside the lemma. For exchange nodes yes only with R1 |
| losses small after the opening | yes: 2K₁S for fed components, gC(g)S for balls, and the sites; all below ηn/200 for α small after c(g) |

*Wording that fits:* "Windows are a fixed share of n, and their degree bound is fixed before g. The exchange nodes together have a fixed share of n as the sum of their mobile degrees, and their leaves are a fixed share of n; the degrees may go up to D\*. This holds with balls and fed components removed; exchange nodes may be next to a ball."

## What may be claimed

After R1 to R6: *for a large tree with at least ηn leaves and ηn non-leaves, and any sites and removed nodes with losses at most ηn/200, windows and exchange nodes exist in amounts that depend on η alone, and the exchange makes the average use of every length and every number even, to the accuracy of Folz's §14.3, with all degrees up to D\* at once.* Status until a reader B writes it: **a written argument, passed by one referee with repairs**.

Not to be claimed: that the middle case is done, or that the tower is gone. Contacts, parity with leaf windows, and the opening's own check are open.
