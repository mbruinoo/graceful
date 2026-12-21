# T(a,b,L): two-port bases close every case except L ≡ 19 (mod 60)

**Result.** A *port* is a gap where leaves of one hub can be added one at a time forever, each a sorted-gap insert
(§1). If a line has an A-port and a B-port in the right relative position, x's and y's can be added in any order
(**two-port lemma**, §1). So one buildable *base* T(a0,b0,L) with two ports gives every T(a,b,L) with a ≥ a0,
b ≥ b0. Four explicit base families, each with a complete bracket count, are written below:

| family | L | base | covers |
|---|---|---|---|
| **F** (fold, §2) | L ≡ 1, 10 (mod 12), L ≥ 10 | T(0,0,L) | every a, b |
| **G** (fold + `p_L x`, §3) | L ≡ 4 (mod 12), L ≥ 16 | T(1,0,L) | a ≥ 1 or b ≥ 1 |
| **W** (wrap, §4) | L ≡ 25 (mod 30) | T(1,0,L) | a ≥ 1 or b ≥ 1 |
| **Z** (zigzag + one two-leaf step, §4) | L ≡ 1 (mod 15), L ≥ 16 | T(1,0,L) | a ≥ 1 or b ≥ 1 |

Together with R3 of [`../families1/WRITEUP.md`](../families1/WRITEUP.md) (L = 1, L ≡ 7, 13 mod 15) and three fixed
bases found by search for L = 4 and L = 19 (§5), they cover **every open triple except those with L ≡ 19 (mod 60),
L ≥ 79**. R4 and F1 are no longer needed outside that class. Status of the two-port lemma and of F, G, W, Z:
argument written, not refereed.

* **Coverage (`python3 coverage2.py 30 40`): 11,396 of the 11,396 open triples** with a, b ≤ 30 and L ≤ 40 (families1
  had 10,092). R3 plus the two-port bases alone also give 11,396.
* All 1,304 triples left open by families1 in that range, plus 7 triples of 219 to 605 dots, were built by `gen2.py`,
  checked by `../families/check.py`, and replayed by the independent `../peelreplay/replay.py`: 1,311 of 1,311
  "graceful at every step" (`python3 gen2.py replay && python3 ../peelreplay/replay.py < all2.chain`).
* **What is left.** With a, b ≤ 30 and L ≤ 200 there are 54,538 open triples; 52,740 are covered and the 1,798 others
  all have L ∈ {79, 139, 199} (`python3 coverage2.py 30 200`). In that class, h = (L−1)/3 is even and
  d = h/2 = (L−1)/6 is odd. The uncovered triples are exactly the open ones in which **both** a and b lie in
  U(L) = {even} ∪ {odd, < d}. The smallest is **(1,2,79)** (85 dots). Search finds a chain for each of the 7 of these
  tried (§6).
* **Correction to the brief.** L ≡ 1 (mod 15) with d odd was not fully covered by families1. Two odd stars both
  smaller than d are left out, first at L = 91 (for example (1,5,91)), because R4 needs an even star and F1 needs a star
  of size at least d. Family Z closes this class.

Attribution: the port and two-port lemmas, the families F, G, W, Z and the negatives below were found in this session
by search plus hand derivation. They rest on the sorted-gap rule T2 and the two-leaf rule T4
(`tools/meet/PROOFS.md`), on the end-insert step T6a, and on the C1 zigzag core of families1. The parity count in §6
is the usual one (sum of lengths ≡ Σ deg·label, as in Rosa 1967). T(a,b,L) itself was not searched in the
literature, so no novelty is claimed.

## 1. Ports and the two-port lemma

A line has m dots on slots 0..m−1 and brackets of lengths 1..m−1. Gap g (0 ≤ g ≤ m) is the place just before slot g.
The *shadow* of g is the set of brackets with one end < g and the other ≥ g.

**Definition.** Gap g is an **H-port** (H a hub on slot h) when (i) its shadow is exactly the k longest brackets,
lengths m−k..m−1, and (ii) a leaf on H put in at gap g has length m−k. That length is h+1−g if g ≤ h, and g−h if
g > h. Then the insert is graceful by T2. An end slot is the case k = 0: a hub on slot 0 has the port g = m.

**Port lemma.** After the insert, the gap on the far side of the new dot from H is again an H-port. That gap is g
again if g ≤ h, and g+1 if g > h.
*Argument.* Take g ≤ h. The new dot is on slot g and H moves to h+1. The new bracket [g, h+1] does not cross gap g.
Every old bracket keeps its crossing status, and the shadow brackets have grown by one, so they are the k longest of
the new line. The new distance from gap g to H is h+2−g = (m+1)−k. The case g > h is the mirror image. ∎

So a port takes any number of leaves; this generalizes "B on an end slot" (families1 §1).

**Two-port lemma.** Let gA be an A-port and gB a B-port of the same line, with shadows of sizes kA ≠ kB. Call the
one with the larger shadow inner (gap gi, hub slot hi) and the other outer (go, ho). Suppose go < gi, ho ≥ gi and
hi ≥ go, or the mirror image of this. Then after a leaf at either port, both gaps (the inserted one as in the port
lemma, the other shifted by one if it lies right of the new dot) are again ports in the same position. So any word
in x's and y's goes in.
*Argument.* The shadows are top sets with S_o ⊂ S_i.
(1) Leaf at gi. The new bracket runs between gi and hi, both ≥ go, so it does not cross go. Every bracket of S_o
lies in S_i and grows by one, so S_o is still a top set. The new dot sits between go and ho, so the distance from
go to ho grows by one, as the port condition at m+1 requires. The inner gap is a port by the port lemma.
(2) Leaf at go. The new bracket runs from go to ho ≥ gi, so it crosses gi. The new shadow of gi is made of three
parts: S_o grown by one (lengths m−ko+1..m), the new bracket (m−ko), and S_i \ S_o unchanged (m−ki..m−ko−1). That is
the ki+1 longest of the new line. The new dot is left of both gi and hi, or left of gi with go ≤ hi, so the distance
from gi to hi is unchanged: m−ki = (m+1)−(ki+1). The outer gap is a port by the port lemma.
In both cases ki > ko still holds and the order of gaps and hubs is kept. ∎

`lines.py` (`is_port`, `compatible`) and `ports.h` implement both. `pcs.cpp` also tests the conclusion directly, by
inserting the words xxxyyy, yyyxxx and xyxyxy at the two ports.

## 2. Family F: the fold (L ≡ 1, 2 mod 4; two ports for L ≡ 1, 10 mod 12)

Let r = (L−3)/2 (L odd) or (L−4)/2 (L even); r is odd. Write w = p_0. The line on N = L+3 dots is

`[p_{r−1} p_{r−3} … p_2 w] [fold] A B [p_1 p_3 … p_r]`,

where fold = (odd p_j, r+2 ≤ j ≤ L, descending) p_{r+1} (even p_j, r+3 ≤ j ≤ L, ascending). So w..p_r is a zigzag
read inside-out from w, with lengths increasing along the path. The rest of the path is folded in the middle around
p_{r+1}. Example L = 34: `p14 … p2 w p33 p31 … p17 p16 p18 … p34 A B p1 p3 … p15`.

**Balance lemma.** Restrict the line to zig dots p_i..p_r (w included only if i = 0), fold dots p_{r+1}..p_j, and a
hub set H (empty; {B}; or {A,B}, the hubs present only after w). Let c be the number of fold dots left of p_{r+1} and
O the number of zig dots on the right block. The restricted line is graceful iff **c = O + |H| − 1**.
*Argument.* Let E be the size of the left block and F the number of fold dots, so N′ = E+F+|H|+O. The zig brackets
join the two blocks alternately from the outside in, so they are N′−1, N′−2, … down to F+|H|+1. The fold gives
1..F−1. Hub j (j = 1, 2) sits right after the fold, opposite w (slot E−1), and has length F+j. That leaves F for the
jump p_r–p_{r+1}, whose length is N′−1−(E+c) = F+|H|+O−1−c. ∎

**Chain.** Start with the line p_{r+1} p_r (c = 0, O = 1). Then take the zig dots p_{r−1}, …, p_1, w in order. An even
one (w counts as even) goes in alone. An odd one is paired, in one two-leaf step, with the next odd fold dot; if the
next fold dot is even, it first goes in alone. Then D(B, next odd fold dot), D(A, next odd fold dot), and the last
even fold dot if L is even. Singles leave c, O and |H| fixed, and pairs raise both sides by one, so every line is
graceful by the balance lemma. At the end O = (r+1)/2, |H| = 2 and c = (r+3)/2. That is the number of odd j in
[r+2, L], which is how r was chosen. Every new dot is a leaf on an old one (p_{i−1} on p_i, p_{j+1} on p_j, A and B
on w), and the two dots of a pair are not adjacent.

**Ports.** The A-port is the gap E between w and the fold. Its shadow is the zig plus A–w and B–w, the r+2 longest
brackets, and a leaf there on A has length F+1 = N−(r+2). The B-port is the gap z+q, where z = E+c is the slot of
p_{r+1}, F_e is the number of even fold dots (p_{r+1} included) and q = (F_e+2)/3. A fold bracket of length ℓ crosses
gap z+q iff ℓ ≥ 2q: its right end is z+ℓ/2 for ℓ even and z+(ℓ−1)/2 for ℓ odd. The jump, A–w, B–w and the zig all
cross it. So the shadow is the brackets of length ≥ 2q. A leaf there on B has length E+F+2−(z+q) = F_e+2−q = 2q. ✓
q is an integer iff L ≡ 1 (mod 12) (L odd, F_e = (L+3)/4) or L ≡ 10 (mod 12) (L even, F_e = (L+6)/4). The B-port has
the larger shadow N−2q > r+2, and gA = E < gB < slot(A) < slot(B). This is the two-port position.
`python3 famF.py 60` checks the chain for every L ≡ 1, 2 (mod 4) from 5 to 58, and lists the ports: two ports
exactly at L ≡ 1, 10 (mod 12).

## 3. Family G (L ≡ 4 mod 12, L ≥ 16): base T(1,0,L)

Let r = (L−6)/2 (odd). The line is

`[p_{r−1} … p_2 w] p_L x [fold′] B A [p_1 p_3 … p_r]`,

where fold′ = (even p_j, r+3 ≤ j ≤ L−2, descending) p_{r+1} (odd p_j, r+2 ≤ j ≤ L−1, ascending).

**Chain.** As in F, with the roles of the fold's two sides swapped: an odd zig dot is paired with the next *even* fold
dot, and the odd fold dots go in alone. Then w, D(B, even fold dot), D(A, even fold dot), and p_{L−1}. The balance
lemma holds as stated, with c = the number of fold dots left of the centre (the evens). At the end c = (r+3)/2 =
O + 1 ✓.
**Last step D(p_L, x).** Before it the lengths are: fold 1..F−1, jump F, B–w F+1, A–w F+2, zig above. p_L and x go
into the two gaps between w and the fold. Exactly the zig, A–w and B–w cross both gaps, so they grow by 2. That leaves
F+1 and F+2 missing. x–A = F+2 (x on slot E+1, A on E+F+3), and p_L–p_{L−1} = F+1 (p_{L−1} is the right end of the
fold, slot E+F+1). ✓
**Ports.** The B-port is gap E (between w and p_L), with shadow the r+2 longest and leaf length F+3. The A-port is
gap z+q in the fold, with q = (L+20)/12 and shadow the brackets of length ≥ 2q−1 (here the fold starts to the right,
so a fold bracket crosses z+q iff ℓ ≥ 2q−1). The leaf length on A is F+2−c−q = 2q−1. q is an integer iff
L ≡ 4 (mod 12). The A-port is inner, and gB = E < gA < slot(B) < slot(A). `python3 famG.py 80` checks this.

## 4. Families W (wrap, L ≡ 25 mod 30) and Z (L ≡ 1 mod 15): base T(1,0,L)

**Core count (C).** Take the outside-in zigzag of the path (A, w, p_1, …, p_k): A on slot 0, w on slot k+1, p_i on
slot (i+1)/2 (i odd) or k+1−i/2 (i even). Then A–w = k+1 and p_i–p_{i+1} = k−i (with p_0 = w). The gap just left of
an even p_e is crossed by exactly the e+2 longest brackets, those at the even dots p_0..p_e. Now put x just left of
p_{e_x} and B just left of p_{e_B}, with **e_x = 2e_B and 5e_B = 2(k−1)**. The e_B+2 longest brackets grow by 2, the
next e_x−e_B by 1, and the holes are k−e_x and k−e_B+1. B–w = e_B/2+1 = k−e_x, and x–A = k+1−e_x/2 = k−e_B+1. So
this core line on k+4 dots is graceful.

**Z** (k = L, L ≡ 1 mod 15, so e_B = 2(L−1)/5 is an even integer). Build the zigzag by end inserts from p_L outward
(T6a, the C1 construction), then one two-leaf step puts x and B in (`famZ.py`). Ports: A is on slot 0, so the right
end gap is an A-port (k = 0). The gap just left of x has shadow (the e_x+2 brackets that crossed x's gap, grown) ∪
{x–A}, which is the e_x+3 longest. A leaf there on B has length e_B/2+2 = (k+4)−(e_x+3), which is exactly 5e_B = 2(k−1).
That is the mirror form of the two-port position: the B-port is inner and the A-port outer at the right end.

**W** (L ≡ 25 mod 30, k = (L−3)/2, t = L−k). The core of (C), with x and B, is wrapped by the outside-in zigzag of
p_{k+1}..p_L: p_{k+1} on the far right end, p_{k+2} on the far left end, p_{k+3} next to p_{k+1}, and so on.
*Wrap lemma.* Restrict to core dots that form a path segment ending at p_k (with or without x and B), plus wrap dots
p_{k+1}..p_j. The line is graceful iff the core part is graceful on its own and ℓ = o_R − 1. Here ℓ is the number of
core dots left of p_k and o_R the number of wrap dots on the right. The wrap brackets are the longest, N′−1 downward,
and the connector p_k–p_{k+1} must be the core size c. It equals N′−1−slot(p_k) = N′−1−(o_L+ℓ), which is c iff
ℓ = o_R−1. A terminal segment of an outside-in zigzag is again a zigzag with lengths 1..c−1.
*Chain* (`famW.py`): start p_k p_{k+1}. Then go down the core path (p_{k−1}, …, p_1, w, A) and up the wrap
(p_{k+2}, …). A core dot right of p_k, or a wrap dot on the left, goes in alone. Otherwise the next core dot and the
next wrap dot go in together. After A comes D(x, B), and then the remaining wrap dots, which are all on the left.
Balance at the end: ℓ = (k+1)/2, o_R = (k+3)/2 for k odd, and ℓ = (k+2)/2, o_R = (k+4)/2 for k even. ✓ x and B lie
right of p_k, so they do not change ℓ, and the core with x and B is graceful by (C). With k = (L−3)/2, the condition
5e_B = 2(k−1) is e_B = (L−5)/5 even, i.e. L ≡ 5 (mod 10). Together with L ≡ 1 (mod 3) that gives L ≡ 25 (mod 30).
*Ports.* The gap right of the core (just right of w) is an A-port. Its shadow is the wrap plus the connector, the t
longest brackets, and the leaf length to A on core slot 0 is the core size k+4 = N−t. The gap just left of x is a
B-port, with shadow its core shadow plus connector plus wrap (the e_x+3+t longest) and leaf length e_B/2+2 as in Z.
The B-port is inner, and the A-port outer on its right with A left of both: the mirror form.
`python3 famW.py 400` and `python3 famZ.py 200` check chain and ports for every L of the class up to 385 and 196.

## 5. Small cases, generator and checks

* L = 4: base T(0,0,4), the line `B p1 A p3 p2 p4 w` with ports 6 (A) and 3 (B), built as B-w, p1, p2, p3,
  D(A, p4) (found by `pcs.cpp`).
* L = 19: `pcs.cpp` finds **no** two-port base T(a0,b0,19) with a0+b0 ≤ 4. It checked (1,0), (0,1), (1,1), (2,0),
  (0,2), (2,1), (1,2), (3,0), (0,3), (2,2), (3,1), (1,3), (4,0), (0,4) exhaustively (dead-state memo, 41,695 to
  301,530 nodes each), and also (5,0) and (6,0). It finds bases at (4,1) and (3,2) (seed 1, chains stored in
  `gen2.py`). With the A/B swap they cover every open (a,b) except (1,2) and (2,1), and T(1,2,19) has a direct chain
  (csearch, seed 1). So **L = 19 is closed for every a, b**.
* `gen2.py`: `build(a,b,L)` returns the chain (base, then x's at the A-port, then y's at the B-port, asserting each
  port as it goes). `python3 gen2.py 30 40` builds and checks the 9,768 open triples with a base. `python3 gen2.py big`
  builds 15 triples of up to 605 dots (for example T(150,151,301), T(100,103,334), T(2,9,400), T(1,2,409)). All
  check.

## 6. What remains: L ≡ 19 (mod 60), L ≥ 79

Here no family above applies: L ≡ 7 (mod 12) rules out F and G; L ≡ 4 (mod 15) rules out R3, W, Z; and R4 needs
L ≡ 1 (mod 15). F1 covers a ≥ d with a odd. The open triples left are those with a, b ∈ U(L) = {even} ∪ {odd < d},
d = (L−1)/6.

**Negatives (exact).**
* T(1,0,79) has no two-port base: no chain ends in a line with an A-port and a B-port that pass the three test
  words (`PORT=2 ./pcs 1 0 79 1 1`, exhaustive, 1,941,648 nodes). The same holds at L = 19 for a0+b0 ≤ 4 (§5), so the
  class does not have the small bases that F, G, W, Z provide.
* Other shapes give two-port lines in this class, but none of them is buildable (`peel`, exhaustive reverse search):
  - wrap lines with one x and one y (`wscan2`, L ≡ 19 mod 30): 2 lines each at L = 19 and 49, none buildable;
  - three-layer lines (`layers`): at L = 19, 24 / 22 / 20 lines with (a0,b0) = (0,0) / (1,0) / (1,1); at L = 79,
    8 lines each for (0,0), (1,0), (0,1), (1,1), (2,0). None is buildable.
  Fold lines with up to two extra path dots and two leaves in the middle (`foldscan3.py`) are not graceful two-port
  lines at all at L = 19, 31, 43.
* **Parity (Observation).** F1-type words never give the other parity. With x's in a word, B on slot 0 and A on
  slot 1, `wordscan.py` finds only a ≡ d. It tried every core C1(L−1−e) followed by e graceful single inserts of path
  dots: L ≤ 50 for e ≤ 2, L ≤ 40 for e = 3. Summing the lengths gives the usual parity count
  a·f(A) + b·f(B) ≡ Σ_{i<L} f(p_i) (mod 2), with f the slot. With f(B) = 0 and f(A) = 1, the parity of a is that of
  the path slots, and in these cores the path slots allow only one parity.

**Chains found for remaining triples** (`csearch.cpp`, seed 1, each within seconds): (1,2,79), (1,4,79), (2,1,79),
(4,1,79), (3,2,79), (2,5,79), (6,1,79). What they have in common:
* In every one, the whole path p_1..p_78 is a single zigzag: outside-in from w for five of them, inside-out around a
  middle block for two.
* Every chain ends with a two-leaf step that brings in a leaf of one star together with either a leaf of the other
  star, D(x, y), or the path end, D(p_79, x).
* For (1,b) and (a,1) the line is the outside-in zigzag of (B, w, p_1..p_79) (or of (A, …)) with the other hub put
  in at gap (L+2)/3 by T2, then one D(x, y). The hub on the end then takes every further leaf.
* This shape (`yscan.py`) works at L = 79 and L = 259 but not at 139, 199 or 319, so it is not a family for the class.
* (2,5,79) and (6,1,79) have the shape `[p_78 … p_2 w] [A, B and the leaves] [p_1 … p_77]` with p_79 put in at the
  end. That is family F with an empty fold and the double star in the middle.

## 7. Other dead ends

* *Path end on an end slot* (then the path grows forever by end inserts): `ENDV=… ./cs` finds no such chain for most
  (a,b) at L_0 ≤ 4, for example (3,8), (2,9), (5,6) at L_0 = 1..4. Dropped.
* *Hook lines* `B p1 A [inner] w` always have two compatible ports: x's go just left of w and y's at the right end
  (§1). They are plentiful, for example 22,955 inner fillings at T(1,1,13) (`./hook 13 1 1`). They are almost never
  buildable: at L = 4 all are, at L = 7 only 1 (at (1,0)), and at L = 10, 13 none with a0, b0 ≤ 1
  (`./hook L a0 b0 N | ./peel`).
* Fold lines (`foldscan.py`, `foldscan2.py`): with A, B and up to two leaves in the middle, a two-port fold exists
  only for L ≡ 1, 10 (mod 12). F's chain is graceful for every L ≡ 1, 2 (mod 4) (§2). By the balance lemma, folds with
  r even give L ≡ 0, 1, 2 (mod 4) only, so L ≡ 3 (mod 4) never comes from a plain fold.

## Files

| File | What |
|---|---|
| `lines.py`, `ports.h` | gracefulness, ports, two-port position (Python, C++) |
| `famF.py`, `famG.py`, `famW.py`, `famZ.py` | the base families with their chains; each checks chain and ports (`python3 famF.py 60`) |
| `gen2.py` | all bases, growth at the ports, checks (`python3 gen2.py 30 40`, `big`, `replay` → `all2.chain`) |
| `coverage2.py` | covered and uncovered open triples together with families1 (`python3 coverage2.py 30 40`) |
| `pcs.cpp` | chain search with a port condition on the final line (`PORT=1` B-port, `2` two ports, `3` A-pair-port + B-port) |
| `peel.cpp` | exhaustive reverse search: is a given final line buildable (up to 256 dots) |
| `csearch.cpp` | families1's free search, plus `ENDV=k` (vertex k on an end slot) |
| `hook.cpp`, `foldscan*.py`, `wscan.py`, `wscan2.cpp`, `zscan*.py`, `layers.py`, `layers.cpp`, `yscan.py`, `c1scan.py`, `wordscan.py` | the scans of §6–7 |

Build: `g++ -O2 -o pcs pcs.cpp` (likewise `peel`, `cs` from `csearch.cpp`, `hook`, `wscan2`, `layers`). Binaries,
`.chain` and `.txt` outputs are not committed.
