# Referee report port_A: families2, endgame, lastleaf, defect §1 (21 Dec 2026)

**Result.** No all-sizes argument in the four items is false. The two-port lemma, the four base families F, G, W, Z
and the coverage claim "every open T(a,b,L) except L ≡ 19 (mod 60), L ≥ 79" all hold. The sorted-gap evolution rule
and the "near-miss never lacks a repair gap" statement in the endgame write-up hold. Three things are repaired here:

* In the Y(k,2) last-move construction the T2 chain before the near-miss was only checked by script (k ≤ 24). A
  short all-k argument is written below (§3).
* One small number is wrong: the families2 correction says the L ≡ 1 (mod 15), d odd gap in families1 first appears
  at L = 91. It first appears at **L = 76, (1,5,76)**.
* One table cell in defect §1.3 is wrong: the second shape's shadow is the top set {3..9}, not {5..9}.

In the defect comparison, "neither implies the other" was only argued in one direction by example. Both directions
now have a concrete witness (§4).

My code is in [`work_portA/`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/).
It shares no code with the authors' programs. The families were rebuilt from the text of the write-up, not from
`famF.py` and the other family scripts. In every range checked it found 0 disagreements with the claims, apart from
the two numerical errors above.

| # | item | where | verdict |
|---|---|---|---|
| 1a | Definition of a port; port lemma (a port takes any number of leaves) | [families2 §1](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/families2/WRITEUP.md) | NO GAP FOUND |
| 1b | Two-port lemma | families2 §1 | NO GAP FOUND |
| 1c | Family F (fold): balance lemma, chain, ports, two ports iff L ≡ 1, 10 (mod 12) | families2 §2 | NO GAP FOUND |
| 1d | Family G (L ≡ 4 mod 12, L ≥ 16), base T(1,0,L) | families2 §3 | NO GAP FOUND (chain order is described tersely but is determined) |
| 1e | Core count (C); families Z (L ≡ 1 mod 15, L ≥ 16) and W (L ≡ 25 mod 30), wrap lemma | families2 §4 | NO GAP FOUND |
| 1f | Fixed bases L = 4 (T(0,0,4)) and L = 19 ((4,1), (3,2), direct chain T(1,2,19)) | families2 §5 | Computer facts, **confirmed by independent replay** |
| 1g | Coverage: every open triple except L ≡ 19 (mod 60), L ≥ 79 | families2 headline, §6 | NO GAP FOUND (residue argument written below); all quoted counts reproduced |
| 1h | Correction: families1 misses odd–odd pairs below d when L ≡ 1 (mod 15), d odd, "first at L = 91" | families2 headline | The substance holds. **"First at L = 91" is FALSE**; the smallest is (1,5,76). REPAIRED; coverage unaffected (Z covers it) |
| 2a | Sorted-gap evolution rule after a T2 insert | [endgame §3.2](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/endgame/WRITEUP.md) | NO GAP FOUND |
| 2b | The near-miss never lacks a repair gap | endgame §3.3, item 5 | NO GAP FOUND |
| 3 | Y(k,2): explicit final line, last move a near-miss (tip x first, then a B-leaf), after a chain of single inserts, every k | [lastleaf §3](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/lastleaf/WRITEUP.md) | Final line and N move: NO GAP FOUND. T2 chain: GAP (only checked, k ≤ 24), **REPAIRED** for every k |
| 4a | Counts 1152, 384, 144 (and 0 second insertions, 0 adjacent joint insertions) | [defect §1.1](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/defect/WRITEUP.md) | Reproduced exactly |
| 4b | All 144 joint moves are one-band moves (up band of width 1 after x, repaired by B2); none is N or its mirror | defect §1.3 | NO GAP FOUND. One table cell is **FALSE as written** (shape 2 shadow {5..9} should be {3..9}); REPAIRED, and the conclusion is unchanged |
| 4c | Quantifiers: neither statement implies the other | defect §1.4 | NO GAP FOUND. The writeup gives a concrete witness for one direction only; I add one for the other |

**Argued for all sizes** (checked by me line by line): 1a–1e, 1g (the residue arithmetic, given R3 of families1,
which is **Proved** in [README §25](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)),
2a, 2b, and item 3 with the repair below. Item 4c is a logical point; it needs one example in each direction, and
both are given.

**Computer facts only:**
* The fixed bases at L = 4 and L = 19, which were found by search. I confirmed them by replay.
* The families2 negatives of §6–7, including "no two-port base T(a0,b0,19) with a0+b0 ≤ 4" and "T(1,0,79) has no
  two-port base". I did not check these, and the coverage claim does not need them.
* The counts in item 4.
* Every Observation and search table in endgame and lastleaf outside the two items sent to me. These were not
  refereed.

---

## 1. families2: ports, the four bases, coverage

Setting: m dots on slots 0..m−1, gap g just before slot g. The shadow of g is the set of brackets with one end below
g and the other at or above g. An **H-port** is a gap whose shadow is exactly the k longest brackets (lengths
m−k..m−1), and where a leaf on hub H inserted at g has length m−k. That length is h+1−g if g ≤ h, and g−h if g > h.
By T2 such an insert is graceful.

**1a Port lemma.** *Claim:* after a leaf goes in at an H-port g, the gap on the far side of the new dot from H (g if
g ≤ h, g+1 if g > h) is again an H-port.
Take g ≤ h, so the new dot is on slot g and H moves to h+1.
* An old bracket crosses the kept gap g iff it crossed the old gap g: low ends below g do not move, high ends at or
  above g move up by one.
* The new bracket [g, h+1] lies at or above g, so it does not cross.
* So the shadow is the old one with every member one longer: lengths m−k+1..m, the k longest of the new line.
* The distance from gap g to H is h+2−g = (m+1)−k, as required.
The case g > h is the mirror image. **NO GAP FOUND.**

**1b Two-port lemma.** *Claim:* let gA be an A-port and gB a B-port with shadow sizes kA ≠ kB. Call the one with the
larger shadow inner (gi, hub slot hi) and the other outer (go, ho). If go < gi, ho ≥ gi and hi ≥ go (or the mirror
image), then after a leaf at either port both tracked gaps are again ports in the same position. So every word in
x, y goes in.

I rederived both cases.
* *Leaf at gi.* The new bracket has both ends at or above go, so it does not cross go. The members of S_o lie in S_i,
  so they all cross gi and all grow by one; S_o grown is the top ko of the new line. H_o is at ho ≥ gi, so it moves
  right by one, and the distance from go becomes (m+1)−ko. The order of gaps and hubs is kept: ho+1 ≥ gi' whether
  gi' is gi or gi+1, and hi' ≥ hi ≥ go.
* *Leaf at go.* The new dot is on slot go and the inner gap becomes gi+1. The new bracket [go, ho+1] crosses gi+1
  because ho ≥ gi. The new shadow of gi+1 has three parts:
  - S_o grown: lengths m−ko+1..m;
  - the new bracket: m−ko;
  - S_i ∖ S_o unchanged: m−ki..m−ko−1.

  Together that is the top ki+1. H_i is at hi ≥ go, so it shifts with the gap and the distance m−ki is unchanged.
  That is (m+1)−(ki+1), as required.

The hypothesis go ≤ ho, which the port distance formula needs, follows from ho ≥ gi > go. **NO GAP FOUND.**

*Brute force* ([`lemma_brute.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/lemma_brute.py)):
the range was every graceful line on m ≤ 8 dots (975 lines), every hub and every port.
* Port lemma: 7,164 (hub, port) cases, each taking 4 leaves in a row at the tracked gap, every line graceful.
* Two-port lemma: every ordered pair of distinct hubs, every pair of ports in the stated position, and every word of
  length ≤ 5. That is 30,940 pairs and 0 failures.
* A side finding: none of the 7,358 port pairs *not* in the stated position survives all words of length ≤ 5. In
  this range the position condition is exactly right.

**1c Family F.** *Claim:* for L ≡ 1, 2 (mod 4), the fold line on N = L+3 dots has a chain of single and two-leaf
inserts, every line graceful. For L ≡ 1, 10 (mod 12), L ≥ 10, the final line has an A-port at gap E and a B-port at
z+q in two-port position.

*Balance lemma.* I rechecked each step.
* The zig dots present are a prefix of the left block and a suffix of the right block. So the zig brackets take
  N′−1 down to F+|H|+1.
* The fold is an inside-out zigzag around p_{r+1}, with lengths 1..F−1.
* The hubs, present only after w, take F+1..F+|H|.
* The jump has length F+|H|+O−1−c.
* So the line is graceful iff c = O+|H|−1. Both directions hold, because every length except the jump is forced.

*Chain counts.* The chain needs (r−1)/2 + 2 = (r+3)/2 odd fold dots. The number of odd j in [r+2, L] is (L+3)/4 for
L odd and (L+2)/4 for L even, and both equal (r+3)/2. That count is how r was chosen.

*B-port.* A fold bracket of length ℓ crosses gap z+q iff ℓ ≥ 2q, and every non-fold bracket crosses. The leaf
length is F_e+2−q, which equals 2q iff q = (F_e+2)/3. Here F_e = (L+3)/4 for L odd and (L+6)/4 for L even, so q is
an integer iff L ≡ 1 or 10 (mod 12). The gap z+q is inside the fold, before A, iff F_e ≥ 3, i.e. L ≥ 10.

**NO GAP FOUND.**

**1d Family G.** I checked the same steps with the roles swapped.
* A fold′ bracket crosses z+q iff ℓ ≥ 2q−1.
* With F = (L+4)/2 and c = L/4, the leaf length F+2−c−q equals 2q−1 iff q = (L+20)/12.
* The last step D(p_L, x) fills exactly the two holes F+1 and F+2.

The chain text ("Then w, D(B,…), D(A,…), p_{L−1}") is terse, but there is only one reading that fits the balance
lemma; my implementation follows it. **NO GAP FOUND.**

**1e Core count (C), Z and W.**
* *(C).* The gap left of an even p_e is crossed by exactly the brackets at the right-side dots p_0..p_e. That is e+2
  brackets, the e+2 longest. The holes after inserting x and B are k−e_x and k−e_B+1.
  - x–A = k+1−e_B always fills the second hole.
  - B–w = e_B/2+1 fills the first iff 5e_B = 2(k−1).
  - e_B = 2(k−1)/5 is automatically even when it is an integer, so p_{e_B} is on the right.
* *Z.* The final line is reached by end inserts (C1) plus one two-leaf step, so the lines are graceful by (C).
  - The right end gap is an A-port with k = 0.
  - The B-port is the gap left of x. Its shadow is the top e_x+3 (lengths k−e_x+1..k+3), and the leaf length
    e_B/2+2 = k+1−e_x again reduces to 5e_B = 2(k−1).
  - The mirror position holds.
* *W.* The wrap lemma is right in both directions. The wrap brackets always take c+1..N′−1, and core brackets are at
  most c−1, so the connector must be c.
  - In the chain, left wrap dots and right-of-p_k core dots go in alone. Each left-of-p_k core dot is paired with the
    next right wrap dot.
  - The right wrap dots after p_{k+1} number o_R−1 = ℓ_final. So the pairing never runs out, and what remains at the
    end is all on the left.
  - x and B lie right of p_k for both parities of k.
  - The ports: the A-port shadow is the wrap plus the connector (the t longest), with leaf length k+4. The B-port
    shadow is the core shadow plus the connector plus the wrap.

**NO GAP FOUND.**

*Independent check of 1c–1e*
([`fams.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/fams.py),
[`check_fams.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/check_fams.py),
[`port_formulas.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/port_formulas.py)).
* Lines and chains were built from the text and replayed: every restricted line graceful, each step 1 or 2 new
  leaves on old dots.
* Ports were found from the definition, and the explicit port gaps of the write-up were compared with them.
* Growth: words xxxxxxxx, yyyyyyyy, (xy)^4, (yx)^4 and three random words of length 30 (12 above L = 120) were grown
  at the tracked ports. Every L of each class up to 400 was run: F 66 values, G 33, Z 26, W 13. Every check passed.
* The F chain is graceful for every L ≡ 1, 2 (mod 4) in [5, 400] (198 values). A two-port pair exists exactly when
  L ≡ 1, 10 (mod 12).

**1f Fixed bases (computer facts, confirmed by replay).**
[`fixed_replay.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/fixed_replay.py)
parses the chains, which I copied as text from `gen2.py`, with its own parser and checks every line.
* L = 4: the 5 lines are graceful; the A-port is 6 and the B-ports are 3 and 7. (6,3) is in two-port position, and
  22 words of length up to 60 all go in.
* T(4,1,19): 18 lines graceful, ports (24, 15), growth passes.
* T(3,2,19): 20 lines graceful, ports (19, 14), growth passes.
* T(1,2,19): 22 lines, all graceful.
* With the A/B swap, the open pairs at L = 19 not covered by the two bases are exactly (1,2) and (2,1).

**1g Coverage.** *Claim:* R3 ∪ {F, G, W, Z} ∪ {fixed bases} gives a chain for every open triple (L ≡ 1 mod 3, a, b
≥ 1, |a−b| odd or ≥ 4), except L ≡ 19 (mod 60), L ≥ 79.

*Residue argument* (mine; the write-up only lists the exclusions in §6):
* R3 covers L ≡ 7, 13 (mod 15) and L = 1. Z covers L ≡ 1 (mod 15), L ≥ 16.
* L ≡ 10 (mod 15): L ≡ 25 (mod 30) is W. L ≡ 10 (mod 30) is even, with L ≡ 10 or 4 (mod 12), so F or G; L = 10 is F.
* L ≡ 4 (mod 15), even part: L ≡ 4 (mod 30) gives F or G, and L = 4 is the fixed base.
* L ≡ 4 (mod 15), odd part: L ≡ 19 (mod 30) splits into L ≡ 49 (mod 60), which is ≡ 1 (mod 12) and so F, and
  L ≡ 19 (mod 60). There L = 19 is fixed, and L ≥ 79 is left.
* Every base here is (0,0) or (1,0), and every open triple has a, b ≥ 1, so with the swap each base covers every open
  (a,b) at its L.

[`coverage.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/coverage.py),
with thresholds taken from the text, reproduces every count quoted:
* a, b ≤ 30, L ≤ 40: 11,396 open triples. R3 plus the two-port bases cover all 11,396.
* L ≤ 200: 54,538 open triples, of which 52,740 are covered with families1 included. The 1,798 uncovered ones lie
  only at L = 79, 139, 199.
* At those three L the uncovered set is exactly the open pairs with a, b ∈ U(L). The smallest is (1,2,79).
* Over L < 3000, the L with no rule are exactly the 49 values with L ≡ 19 (mod 60), L ≥ 79.

**NO GAP FOUND.**

**1h The correction about L ≡ 1 (mod 15).** The substance is right. families1 covers L ≡ 1 (mod 15) only through R4
(a or b even) and F1 (a or b ≥ d with the parity of d). So when d is odd, two odd stars both below d with
|a−b| ≥ 4 are missed. The stated first occurrence is wrong: L = 76 has h = 25 and d = 13, odd, and (1,5,76) is open
and missed. I confirmed this with families1's own `chain_lines`, which returns no chain for (1,5,76) or (5,1,76),
and with my own rule check. **FALSE as written ("first at L = 91"); REPAIRED: first at L = 76, e.g. (1,5,76).**
Coverage is unaffected: 76 ≡ 4 (mod 12), so G also covers it, and Z covers the class anyway.

## 2. endgame: the sorted-gap evolution rule and the repair gap

**2a.** *Claim:* take a graceful line on m dots, a sorted gap g0 with count k0, and a T2 insert there (parent at
distance m−k0). Then:
* the two gaps beside the new dot are sorted: count k0+1 on the parent's side, k0 on the other, and both are ports of
  that parent;
* an old sorted gap of count k survives iff
  - k < k0 and the new bracket misses it (count k), or
  - k > k0 and the new bracket covers it (count k+1), or
  - k = k0 (count k0 or k0+1, as it is uncovered or covered);
* no other gap is sorted.

*Check of the argument.* After the insert:
* the old top k0 have lengths m−k0+1..m;
* the new bracket alone has m−k0;
* every other old bracket is at most m−k0−1.

So a new top set of size t ≤ k0 uses only grown members, and its old shadow was the top t, not covered. A top set of
size t > k0 contains m−k0, so it is covered, and its old shadow is the top t−1. Every new gap other than the two
beside the new dot has the same old brackets over it as its old gap. So "no other gap" is right.

I checked each survival condition forwards:
* k < k0: covering would add m−k0 below a gap in the lengths.
* k > k0: without the cover, m−k0 would be missing.
* k = k0: the gap survives either way.

The two new gaps and their distances (m−k0+1 and m−k0) check out. The k0 = 0 edge case is fine: end gaps are never
covered. **NO GAP FOUND.**

**2b.** *Claim:* hang the first leaf of N one short (distance D = m−1−k0) at a sorted gap of count k0. Then the gap
between the new dot and its parent has the B1 shadow, so N never fails for want of a repair gap.

That gap is crossed by:
* the old shadow, grown: lengths D+2..m;
* the new bracket: length D;
* nothing else.

The line after the first leaf has n = m+1 dots and a down band with D doubled and M = D+1 missing. B1 asks for one
D-bracket, the rows D+1..M−1 (empty here), and the k longest with n−k ≥ M+1. Here k = k0 and n−k = D+2 = M+1. ✓.
The second leaf must then hang on a dot at distance D+2; whether one is waiting is a separate condition, as the
write-up says. **NO GAP FOUND.**

*Brute force* ([`endgame_brute.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/endgame_brute.py)):
the range was every graceful line on m ≤ 11 dots (184,203 lines), every sorted gap, and every parent at the T2
distance.
* 2a: 1,238,166 T2 inserts. The predicted sorted-gap set, with counts, equals the actual one every time: 0
  mismatches.
* 2b: 1,268,844 one-short inserts.
  - Every one gives exactly the down band (D doubled, D+1 missing).
  - In every one, the gap on the parent's side, with a hypothetical leaf at distance D+2, gives lengths 1..m+1 once
    each.
  - Where a dot really sits at distance D+2 (1,257,346 cases), the actual insert is graceful.

## 3. lastleaf: Y(k,2), the tip last by one near-miss

*Claim (§3).* Take n = k+8 and any 3 ≤ s ≤ n−5. The line below is a graceful line of Y(k,2):
c 0, u 1, w n−3, A n−2, B n−1, B-leaves on 2 and s+1, x on s, A-leaves on {3..n−4} ∖ {s, s+1}.
Removing x and the B-leaf on s+1 gives a graceful line on m = n−2 dots. The move back is a near-miss:
1. x goes in at gap s, on w, at distance D = m−2−s, one short of T2. The shadow of gap s is the top s+1.
2. The B-leaf goes in at gap s+1, at distance D+2 from B.

The m-dot line is reached by single (T2) inserts: start c–B, add A, u, the first B-leaf and w, then the A-leaves.

*Final line and N move.*
* The length bookkeeping of both lines is right.
* The shadow of gap s in the m-dot line is {m−1, m−2, m−3, m−4} ∪ {m−2−t : 3 ≤ t < s} = {m−1−s, …, m−1}.
* x on w lands at distance D, and the middle line has D doubled and D+1 missing.
* The second gap s+1 lies between x and its parent w. Its shadow is the grown top s+1 plus the bracket x–w (row D),
  which is exactly B1 with k maximal.

**NO GAP FOUND.**

*T2 chain: GAP, repaired.* The write-up says "the T2 part is only checked, not argued" (k ≤ 24). An argument for
every k: **add the A-leaves in slot order, each just left of w.**
* When j A-leaves are present, the line is c 0, u 1, b1 2, A-leaves 3..j+2, w j+3, A j+4, B j+5 on m′ = j+6 dots.
* Its lengths are c–u 1, A–t = (j+4)−t ∈ {2..j+1}, u–w j+2, B–b1 j+3, c–A j+4, c–B j+5: exactly 1..m′−1. So every
  stage is graceful.
* The first five steps are c–B (1), c A B (1, 2), c u A B (1, 2, 3), c u b1 A B (1, 2, 3, 4) and c u b1 w A B
  (1..5), all graceful.

A graceful single insert is always a T2 insert by T2. So the whole chain is single T2 inserts, for every k ≥ 1.
**REPAIRED.**

*Check* ([`ylast.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/ylast.py)):
every k ≤ 60 and every s in [3, n−5], 1,890 (k, s) pairs. Each passes all of: final line graceful, pre-move line
graceful, sorted gap of count s+1, x at distance D, the down band, the second shadow, distance D+2, and the chain
above replayed line by line.

## 4. defect §1: Younso's two-edge arm

**4a Counts** ([`younso.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/younso.py),
own backtracking over bijections of P = AB, BC, BD, Cu, Dr + four leaves at A):

| quantity | result |
|---|---|
| graceful orders of P | 1,152 |
| graceful first insertions of x at r | 384, one in each of 384 orders |
| graceful second insertions of y | 0 |
| joint insertions | 144 in total, 0 adjacent |
| orders admitting a separated joint insertion | 144, one move each |

All reproduced.

**4b One-band claim.** *Claim:* each of the 144 joint moves, split as "x alone, then y", passes through an up band of
width 1 (M+1 doubled, M missing), which y repairs by B2; none is N or its mirror. I checked B2 directly on every move,
with width 1 and band = one of the two D-brackets: the shadow of y's gap is {every bracket of length ≥ e} minus one
D-bracket, with e ≤ M. It holds for **all 144**.

The three shapes, 48 each:

| doubled / missing | shadow of x's gap in P | x-bracket, y-bracket | slots apart |
|---|---|---|---|
| 3 / 2 | {2, 4..9} | 4, 2 | 2 |
| 4 / 3 | **{3..9}** | 4, 2 | 2 |
| 5 / 4 | {4, 6..9} | 6, 4 | 4 |

The write-up's table gives "top set {5..9}" for the second shape. That cannot be right: inserting x with bracket 4
into the shadow {5..9} would make 4 doubled and **5** missing, a *down* band. The shadow is {3..9}, which is B5 with
e = 4 and the block {M} = {3} directly below. The sentence "the one shape with a top-set shadow has e = M − 1" is
still right, and so is the conclusion that none of the shapes is Uwnim. Shape 2's first half is in fact exactly
Uwnim's first half (top set M..m−1, leaf at distance M+1). It differs only in the repair, e = 2 = M−1 instead of M.
**Table cell FALSE as written; REPAIRED; the claims of §1.3 stand.** That none is N follows because N makes a down
band, and all 144 are up. That T4 does not apply is also right, because x is not a leaf.

**4c Quantifiers.** The two statements:
* *His:* for this P and r, every graceful line of P and every graceful insert of x at r is followed by no graceful
  insert of y.
* *Ours:* T has no chain of single inserts.

Both non-implications need a witness.
* *His does not imply ours.* The witness is his own target. It is not one of our four trees: I found the four 12-dot
  trees without a chain with my own forward search
  ([`stuck12.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/stuck12.py),
  547 of 551 trees reached, 4 not), and the target is not among them. So the target has chains.
* *Ours does not imply his.* The write-up argues this only in principle. Here is a witness
  ([`quant.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/quant.py)).
  For **each** of the four chainless 12-dot trees and **each** way of writing it as P′ + r–x–y, some graceful line of
  P′ takes x at r and then y at x as two graceful single inserts. There are 12 to 64 such (line, gap, gap) triples
  per decomposition, and 11 decompositions in all. So on these trees ours holds and his-type statement fails. These
  P′-lines are necessarily not chain-built.

The derived statement "if T has no chain, no *chain-built* line of P′ takes x then y" is immediate. **NO GAP FOUND**,
and both directions now have a witness.

## Files and how to run

All in [`work_portA/`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_portA/),
Python 3, no dependencies:

```sh
cd tools/meet/referee/work_portA
python3 lemma_brute.py 8 5        # 1a, 1b (47 s)
python3 check_fams.py 400         # 1c-1e chains, ports, growth (15 s)
python3 port_formulas.py 400      # explicit port gaps of the write-up
python3 fixed_replay.py           # 1f
python3 coverage.py               # 1g, 1h
python3 endgame_brute.py 11       # 2a, 2b (30 s)
python3 ylast.py 60               # 3
python3 younso.py                 # 4a, 4b
python3 quant.py                  # 4c (runs stuck12.py first; 20 s)
```

No other referee report on these items was consulted.
