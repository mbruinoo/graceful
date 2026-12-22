# Referee lobster_B: lobsters with enough leaves, `src/lobster/WRITEUP.md`

**Result.** The argument holds. I found **no gap** in Theorem 1, Theorem 2, or the end piece. One sentence of the summary is **false** for a spine of
one node (smallest case 7 nodes); it needs "at least two spine nodes". Three things can be added:

1. **"Enough" has an explicit formula** (§2): C = (g + 1)(2M² + 1)^(m − 1), with m the number of arms in the group, g the greatest common divisor of their sizes, and M the largest size divided by g.
2. **For one arm each, Theorem 2 is exact** (§3). The write-up has this as an Observation for arms up to 5 leaves; there is a short argument for all sizes.
3. **A single spine node has a gap with every arc above it only if it has at most two arms** (§4), however many leaves it has.

**Literature: partly known.** Pairs of neighbours with the same arms, any leaves, are Ghosh's (2013). The general statement was **not found** in a moderate search in which
many of the closest papers could not be opened (§6). The leaf hand-over is **not** the Hrnčiar–Haviar transfer. It is an instance of a principle that Ghosh states by example: move 1's in the matrix so that the set of lengths stays the same.

Refereed text: [`src/lobster/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/lobster/WRITEUP.md).
My code: [`work_lobster_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_lobster_B); it imports nothing from `src/lobster`. I read no other `lobster*` report.

| Step | Verdict |
|---|---|
| Summary: "every spine node has an arm and enough leaves: graceful, with a gap under every arc" | **FALSE** for a spine of one node: three arms of one leaf each, 7 nodes, and no number of extra leaves helps (§4). Right from two spine nodes on |
| "Groups of two and three always suffice" | same repair: at least two spine nodes |
| Step 0, rings nest | **NO GAP FOUND**. Classical (Huang, Kotzig and Rosa 1982; also Ghosh, Prop. 3.6) |
| Step 1, starting line for two nodes | **NO GAP FOUND** |
| Step 2, handing over | **NO GAP FOUND** |
| Step 3, a loop exists | **NO GAP FOUND**; made explicit in §2 |
| Step 4, three nodes | **NO GAP FOUND** |
| Theorem 2 | **NO GAP FOUND** |
| One armed node left at the end, K ≥ 5m − 4 | **NO GAP FOUND**; the bound is not least |
| "Theorem 2 is least for one arm each" | Observation there; argued for all sizes in §3 |
| Table of leaf numbers, rows with one arm per node | right, and least for this construction (§5). The two rows with two arms were not checked |

## 1. The exact statement

A *ring* is a graceful line with a gap that has every arc above it, x1 on slot 0 and the last spine node beside the gap.

**Theorem.** Let a lobster have spine x1 … xr, each spine node with some single leaves and some arms of size at least 1. Suppose the spine can be cut into groups of neighbours, each of one of these kinds:

* (i) one node without arms, any number of leaves;
* (ii) two nodes, both with arms, each with at least C leaves;
* (iii) three nodes, the first and last with arms, each of the three (also a middle one without arms) with at least C leaves,

where C = (g + 1)(2M² + 1)^(m − 1) is computed for each group from its own arms. Then the lobster is graceful and the line is a ring. In (ii), if both nodes have m arms, with sums A and B, the
smaller numbers B/g − m at x1 and A/g − m at x2 are enough. One more armed node may stand at one end of the spine, with any number of leaves if it has one arm and at least 5m − 4 if it has m ≥ 2. Then the lobster is
graceful, and nothing is claimed about a gap.

**Corollary.** If r ≥ 2, every spine node has an arm, and every spine node has at least the largest C of the groups used, the lobster is graceful with such a gap. With at most m₀ arms per node and at most L leaves per arm, one C serves
all spines: g ≤ L, M ≤ L, m ≤ 3m₀. So C never depends on r.

The formula is generous: in my runs the walk used at most half of it, usually far less.

## 2. The argument in my own words

**One picture for steps 1 to 4.** Give each leaf of x1 or x2 a *position*: how much longer its edge is than x1x2. Leaves of x2 fill −p … −1, leaves of x1 fill 1 … q, and x1x2 sits at 0.
Hanging a leaf on another centre moves its edge from one position to another:

| Leaf of | goes to an arm of | change | allowed from |
|---|---|---|---|
| x2 | x1, centre at position f | up f | below 0 |
| x1 | x2, centre at position −h | down h | above 0 |
| x2 | x3, centre c slots before x2 | down c | below 0 |

The line stays graceful exactly when the set of positions left equals the set of positions reached. A closed walk that repeats no position, and avoids 0 and the centres f and −h, does that. Every walk point is
a leaf that moves once. The centres of x3's arms lie below −p − 1, outside the walk.

**Choosing the numbers outright.** The write-up says "almost every choice works". Here is one that does. Divide the sizes by g, and let R = 2M² + 1. Let d be the reduced size of the first arm of the last spine node of the group.
Give every other arm its own power of R, the largest to the first arm of x1, and use (g + 1)·d·(power) as its step. The step of the remaining arm is then (g + 1)·S, where S = Σ size × power over the
arms of x1 minus the same sum over the other arms. S > 0 because the top power beats the rest.

* *The ups and downs balance*, by the choice of S.
* *No part of them balances early.* A part that balances gives Σ (d·a′ᵢ − d′·aᵢ)·(±Rⁱ) = 0, with coefficients of size at most M² < R − 1. So all are 0, the part is proportional to the whole, and since the reduced sizes have no
  common divisor it is empty or everything.
* *Equal steps on one node do not occur*, by the same digit argument (coefficients at most 2M² = R − 1).
* *g loops that never meet.* All steps are multiples of g + 1. Start the loops at −1, −2, …, −g. Loop number i stays on numbers ≡ −i (mod g + 1), so it misses the other loops, 0, and every centre. This replaces the write-up's "g starts very close together".
* *Never stuck.* As in the write-up. Below 0 with only downs h left, the position is the start plus those downs, which is ≥ −g + (g + 1) > 0. Above 0 with only ups left it is the start minus ups, below 0.
  With three nodes all c-steps go first and stay below 0; after that the same two lines apply.

*Size.* No position is above the largest f, or below −(largest h), or, with three nodes, below −(g + Σ sizes × c). Each of these is at most (g + 1)R^(m − 1). That is C. More leaves go in at the outer end (x1),
in the row between x1 and the gap (x2), or beside the gap (last node); no position used changes.

**Where the write-up and I differ.** It takes a general real choice and scales up; I choose whole numbers at once. Both are right. Mine gives the bound.

**Theorem 2.** Put near posts at 0, w, 2w, …, uw and far posts at P, P + w, …, P + vw, with w = g + 1 and P = uw + 1. Posts have edges of length 1 + jw, j = 0 … u + v, once each. After n near and f far bunches the next bunch
is either near, with lengths 1 + (n + f + 1)w − t, or far, with lengths 1 + (n + f)w + t, t = 1 … g. Both fill the space between post lengths n + f and n + f + 1. Since the turns go far, near, far, near, … the arms get different posts, and
neither x1 nor x2 is used as an arm. Same as the write-up.

**End piece.** For the arm at y the labels s and y − s have edges y − s and s, so the pair keeps its two numbers. What must be checked is that small s, halves and large y − s stay apart. With o odd arms this needs K > 5m − 4 − o if o ≥ 1, and
K > 3m − 3 if o = 0. K ≥ 5m − 4 covers both. Same as the write-up.

## 3. One arm each: Theorem 2 cannot be improved

**Claim.** Let x1 have K1 leaves and one arm of a leaves, x2 have K2 leaves and one arm of b leaves, g = gcd(a, b). A ring exists **if and only if** K1 ≥ b/g − 1 and K2 ≥ a/g − 1.

*Why.* "If" is Theorem 2. For "only if": in any ring x1 is on slot 0 and x2 is just beyond the gap, so the line has the form of §2, with one up f and one down h.
Below 0 the only step is +f, above 0 the only step is −h. So the leaves that move form closed loops of one fixed map, and these loops live in −h … f − 1. With e = gcd(f, h) there is exactly one loop in each class mod e. The class of 0
is forbidden, so at most e − 1 loops are used. Say t loops are used: a = t·h/e, b = t·f/e, and t divides g. Then f = e·b/t ≥ (t + 1)·b/t = b + b/t ≥ b + b/g. The centre f is one of the K1 + 1 + b far leaf slots, so K1 ≥ f − 1 − b ≥ b/g − 1.
The other side is the same with h.

One reader so far (me), so not **Proved** by the house rule. Exhaustive search over all centres and all hand-overs, straight from the definition, agrees in 312 of 312 cases (a, b ≤ 5, leaf numbers from 0 to one above the bound).
This is about *rings*. It does not say that the lobster below the bound is not graceful.

## 4. A single spine node: at most two arms

**Claim.** A node x with any number of leaves and three or more arms (sizes at least 1) has no graceful line with a gap under every arc.

*Why.* Turn the line so that x is left of the gap, on slot x. All its neighbours are to the right, and everything to the right is a neighbour of x. So x uses the consecutive lengths P − x … n − 1 − x, P being the first slot right of the gap.
The other nodes on the left are arm leaves. They must supply the x lengths above that range and the P − x − 1 below it. A leaf on slot j > x cannot reach length n − x, so the x leaves on slots 0 … x − 1 take exactly n − x … n − 1. If leaf j hangs at n − 1 − dⱼ,
the numbers j + dⱼ are 0 … x − 1 in some order. Their sum forces every dⱼ = 0, so all these leaves hang at n − 1. In the same way all leaves right of x hang at P. So at most two nodes have leaves of their own.

The 7-node case is the spider with three legs of 2, the well-known smallest tree without an α-labelling (Rosa 1967). Direct search agrees for arms 1, 1, 1 with 0 to 4 leaves. One reader so far. So for a lone node losing the gap is unavoidable, not a weakness of the method.

## 5. Attacks

Every labelling is tested on the bare tree: labels 0 … n − 1 once each, lengths 1 … n − 1 once each, connected, and the same tree as the one asked for (compared as unrooted trees), plus the gap where it is claimed.

| Attack | Outcome |
|---|---|
| Theorem 2: 1 to 6 arms, common divisors 1, 2, 3, 7, sizes 1 against up to 280 | 12,000 right, half exactly at the bound; largest 2,245 nodes |
| Formula of §2: 13 shapes of two or three nodes (arms 1–1 up to 1–3–1), sizes such as 6, 10, 15; 1 against 30; 2 against 40 | 1,725 right, at the least fit, at C, and in between; largest 159,439 nodes |
| the same walk with one leaf less than it uses | refused every time it was tried |
| Step 3 and 4 with random steps up to 10¹², not my special ones | 4,000 choices: never stuck, no position twice |
| End piece, 1 to 6 arms, sizes to 60 | 50,340 right for K ≥ 5m − 4; also no clash at 5m − 5 in 15,000 tries |
| Whole lobsters, spines of 1 to 95 nodes, mixed groups, with and without an end piece | 1,500 right, 913 with the gap; largest 4,900 nodes |
| Controls (one edge moved) | caught every time |
| Arms 1, 2 against 1, 3 without leaves | a ring exists, as the write-up says |
| Three nodes, one arm each, sizes to 2 and to 3: least common leaf number | 5 and 8 (middle armed), 1 and 2 (middle bare): the write-up's numbers, and least for this construction |

Unequal numbers of arms need few leaves in small cases: 1 against 1, 1 has a ring with one leaf on x1 and none on x2.

## 6. Literature

**Verdict: partly known; the general theorem not found.** Strength of the search: **moderate**. I read the lobster passages of Gallian's survey (29th edition, 6 Nov 2026) with their references, one Mishra–Panigrahi paper's class definitions, Section 4 of Ghosh, the
lobster and transfer sections of Superdock, Krop's statements, three of Younso's abstract pages, and ran twelve web searches. The papers closest in style are mostly closed to this machine (list below), so "not found" is weaker than it sounds.

| Source | What it covers | Against this theorem |
|---|---|---|
| [Ghosh 2013](https://arxiv.org/abs/1306.2932), Cor. 4.12, 4.14 (read) | neighbours in pairs with equally many arms and sizes tied by his (4.1), (4.2); any leaves; with the gap | **Known part.** Contains every pair with the same arms, all of one size. Three arms s, s, t against t, t, s need no leaves there; Theorem 2 asks for some |
| same, Thm 4.2, Cor. 4.3, Thm 4.5 (read) | pairs with the same arms in any sizes, under a parity condition or with one leaf; "pairwise linked" lobsters | **Known part**, graceful only |
| same, Prop. 3.6 (read) | joining lines with gaps end to end | Step 0 |
| [Barrientos 2019](https://dergipark.org.tr/en/pub/ujma/article/520682) (**not opened**; from [Gallian](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS6)) | k copies of one caterpillar of diameter 4, centres joined in a row; with the gap | two arms p, q on every spine node, always the same p, q. If p ≠ q no leaves seem to be needed, so it is not contained in Theorem 2 |
| [Mishra and Panigrahi 2010](http://dml.cz/dmlcz/140703) (class definitions read) | odd, even and pendant branches in up to six combinations along the spine | every spine node except one end has **even degree**, and the combinations come in a fixed order. No leaf threshold, no such parity here: they overlap, neither contains the other |
| Wang, Jin, Lu and Zhang 1994; Mishra and Panigrahi 2005, 2006, 2008 (**not opened**; as described in the 2010 paper) | the same kind | the same even-degree condition, by that description |
| Ng 1986; Chen, Lü and Yeh 1997 (**not opened**; as described there, firecrackers also in [Superdock](https://arxiv.org/abs/1403.1564)) | at most two kinds of branch | here any number of kinds |
| Morgan; Broersma and Hoede; [Krop](https://arxiv.org/abs/1402.3994) | a matching missing at most one node | fails as soon as leaves pile up |
| Luiz, Campos and Richter 2019 (**not opened**, search summary only; not in the write-up) | degree 3 lobsters under conditions; trees with a perfect matching; with the gap | degree 3 or matching |
| [Younso, degree 3](https://hexagonmath.org/2611.01156v1); a [degree 4 claim](https://github.com/sparklesviii23/solved-conjectures/issues/59) (search summary only, unverified) | small degree | here any degree |
| [Younso, leaf thresholds](https://hexagonmath.org/2612.01813v1) (abstract) | any tree of order n with new leaves: two nodes with 16000n each are enough | needs far fewer nodes with leaves, but the number grows with the tree; ours does not |
| [Younso, all large trees](https://hexagonmath.org/2612.01789v4) (abstract; not peer reviewed) | would make all but finitely many members graceful | no size given, no gap |

**Is the hand-over the classical transfer? No.** In the Hrnčiar–Haviar transfer (Lemma 2.44 in [Superdock](https://arxiv.org/abs/1403.1564), Lemma 2.3 in [Mishra and Panigrahi](http://dml.cz/dmlcz/140703)) one or two
leaves go from u to v with u₁ + u₂ = u + v, and the line is graceful after *every* transfer. In a hand-over the leaf goes from x2 to an arm of x1 (or the mirror case), and both are on the same side of the gap with the leaf on the other. Then u₁ + u₂ = u + v is impossible, one edge changes
its length, and only the whole loop is graceful. The nearest relative is [Ghosh](https://arxiv.org/abs/1306.2932), Example 4.15: he shifts 1's in the matrix of a line with a gap, "keeping the same set of box-values", to reach further lobsters.
A hand-over loop is such a shift. The write-up should cite this. I did not find there a rule for when a loop exists, nor the "never stuck" argument.

**Smallest members outside the classes I could check.** Built by Theorem 2, armless nodes and an end piece; every filter leans towards "known"; diameter at most 7 counted as known (Wang, Yang, Hsu and Cheng, via Gallian). Notation: (leaves; arm sizes) along the spine.

| Kind | Nodes | Example |
|---|---|---|
| graceful | 14 | (0; 2) (1; 1) (0; –) (1; –) (0; 1) |
| with the gap | 15 | (0; 1) (0; 1) (0; –) (1; 1) (0; 2) |
| every spine node armed | 17 | (0; 1) (0; 1) (0; 2) (1; 1) (0; 1) |
| every spine node armed, with the gap | 20 | (0; 1) (0; 1) (0; 1) (0; 1) (1; 1) (0; 2) |

"Smallest" is within what these three constructions build. All trees to 35 nodes are graceful by computer (Fang), so as a statement about gracefulness alone a member needs 36 nodes. The write-up's example (1; 1) (2; 2) (4; 2) (0; 4) (2; 1) (2; 3) has 36, my builder labels it, and it is in none of these classes; its
largest degree is 7, so the degree 4 claim would not cover it either. **Not excluded:** the unopened papers, and gluings of smaller known lines (Huang–Kotzig–Rosa), which form an open-ended class.

**Could not open** (blocked hosts, or no copy tried): Barrientos 2019; Mishra–Panigrahi 2005, 2006, 2008 and IJMTT 2011; Panigrahi–Mishra 2008; Mishra–Panda–Dash 2011; Mishra–Panda 2014 (two papers); Mishra–Bhattacharjee 2015; Mishra–Rout–Nayak 2017; Mishra–Panda–Bhattacharjee 2021;
Sethuraman–Jesintha 2008; Wang–Jin–Lu–Zhang 1994; Chen–Lü–Yeh 1997; Ng 1986; Morgan 2002; Morgan–Rees (Skolem sequences, lobsters); Abhyanker; Luiz–Campos–Richter 2019; Lapierre–McGuinness 2015 (trees hung on a line with a gap: worth reading); Zhao–Ma–Yao (super lobsters, with the gap: worth reading); the arXiv search
interface. The 2014–2021 Mishra papers and Barrientos 2019 are the ones to open before anyone says more than "not found".

## 7. Changes asked for

1. Add "with at least two spine nodes" to the result and to "groups of two and three always suffice".
2. State C (§2), and that a bare middle node of a group of three also needs C leaves; the theorem says it, the summary does not.
3. Replace the Observation on one arm each by the argument of §3, if the other referee agrees.
4. Literature table: add Ghosh Thm 4.2, Cor. 4.3, Thm 4.5 and Example 4.15; Luiz, Campos and Richter; what Gallian says about Barrientos.

## 8. Run it

```sh
cd tools/meet/referee/work_lobster_B     # plain python3, about 2 minutes in all
python3 attack.py      # builders of §2 and the attacks
python3 exact.py       # §3 and §4 by exhaustive search
python3 triple.py      # three nodes, least leaf numbers
python3 smallest.py    # smallest members outside the known classes
```
