# Referee A: fresh eyes, sections 1 to 4 (1 January 2027)

- **Theorem A (stretch): holds.** But it is close to work already in this repository, which the page does not cite.
- **Lemma 1 (two edges in one graceful tree): holds.** The exceptional list is complete (all trees to 12 nodes).
- **Theorem B (small number rules are shifts or mirrors): holds.**
- **Theorem C (what a shift takes in): holds.**
- **"Result first", third bullet: fails as worded.** It needs "that keeps v on 0".

Text: [`notes/fresh_eyes.md`](../../../notes/fresh_eyes.md). No step of the four arguments was found wrong.

## To fix

**1. The third bullet is false without a qualifier.** "Between 'leaves on v' and 'make the tree at least about a third
larger' no fixed number rule exists." Counterexample: hang a path of 2 new nodes on v by one end. It has the
α-labelling 0, 2, 1 along the path, with v on 1, next to the gap. So by Theorem C (2) the rule x → x+1 works for every
graceful tree with v on 0, with s = 2 (within the theorem's range from m = 9). It is a fixed rule, small, and not
leaves on v. The page's own bullet 2 says this. Suggested: "no fixed number rule **that leaves v on 0** does anything
except add leaves on v". (v on 0 is the only node whose number is known in advance.)

**2. Theorem A's nearest prior work is README section 15.**
- [Theorem 13 (fattening)](../../../README.md#15-composition-fattening-and-explicit-rules-for-spider-families): S on h
  edges plus 2h+1 copies of T at the root, numbers (2h+1)·label + a window, copies crossed by a fixed permutation δ,
  and r − δ(r) takes each value once. That is the stretch with H = S and π = δ.
- [Core fattening](../../../src/attack/composition/REPORT.txt) (README line "Proved (core fattening)"): a connected part
  C containing the root; 2h leaves at the parent end of every edge of C; the branches outside C multiplied 2h+1 times.
  That is the stretch with π = 0 on C and π = δ below, **including the leaf form** (two extra leaves for each child).
- Both assume growth placements of T and conclude a growth placement. Theorem A assumes only a graceful labelling with
  v on 0, and allows any recipe, edge by edge. That is the part to claim; the window argument and the leaf form are
  not new to the notebook. "We have not found this form" and section 7's "I3 was not in the dead list" should say so.
- Rule B (block designs, same section and `src/attack2/comprules/REPORT.txt`) is a relative (multiply by t, fill with
  leaves), but it gives whole blocks to one owner; the leaf form is not literally a case of it.

**3. Small wording.** README Lemma 6 is stated for growth placements. What is used here is the plain fact that a new
leaf on the node numbered 0 takes the next number. "It cuts a tree of n nodes down" should read "a tree of this form".

## Scope of Theorem B, in one plain sentence

It does not rule out a step that looks at the small tree or its labelling before choosing the rule, moves different
nodes by different rules (two sides: only checked to m ≤ 9), is only asked to work on a narrower kind of labelling
(α-labellings, "ready" ones), or adds more than about a third of the small tree.

## Prior work outside the repository

- Koh, Rogers, Tan 1980 and Burzio, Ferrarese 1998 ([our notes](../../../notes/papers_read_5.md)): their blocks carry a
  copy of a tree and one edge joins two blocks. The stretch's blocks carry no edges, and k edges join them. Neither
  contains Theorem A or its leaf form.
- One special case **is** classical (Stanton, Zarnke; Koh, Rogers, Tan, Theorem 1(b)): v a leaf of T′, every π
  one-to-one, H a star at v. Then T is k copies of a branch joined by their bases to v, plus leaves on v.
- With v of higher degree, the copies are glued at v itself. The 1980 Theorem 4 and the 1979 Theorem 1 need a condition
  on the root's neighbours for that; Theorem 13 and the stretch pay with h extra edges instead.
- Koh, Rogers, Tan 1979, "Two theorems on graceful trees": not read.
- Mavronicolas and Michael, *A substitution theorem for graceful trees* (Discrete Math. 309, 2009): **not opened**.
  gnosis.library.ucy.ac.cy, www.sciencedirect.com and ajc.maths.uq.edu.au did not resolve from this session (network
  settings). Search summaries and our `src/attack2` notes say it substitutes possibly different trees of equal size.
  Whether Theorem A is a case of it is **not settled**.

## What was checked, and how

Programs in `work_fresh_eyes/`, written from the statements; the author's were opened afterwards.

**Theorem A.** By reading: k odd is what makes −h…h symmetric under sign; x = v has π = 0 and lengths kD + r; h = 0
gives back T′; H's block 0…h and the first copy block h+1…3h+1 are adjacent; node count k(m−1)+h+1; T is a tree.
`thmA.py`: exhaustive for h ≤ 2, m ≤ 5 (m ≤ 4 at h = 2), every H and every recipe (4,184 cases); 4,000 random cases,
h ≤ 4, m ≤ 60 (above 14 nodes T′ is a path). Recipe counts 3, 31, 675, 25,231 and 2, 6, 28, 244 agree. The use of
"more leaves on v are free" is right (see point 3). With every π one-to-one the crossing changes the labelling, not the
tree.

**Lemma 1.** By reading: the cases (Q inside P; d ≠ a; d = a with c > 0; c = 0 with b = L, or b < L and a ≥ 2, or a = 1)
cover everything; steps 5 and 6 connect, including p − z = z. `pairs.cpp` lists every graceful tree for m ≤ 12
(1,112,032 trees at 12): the missing pairs are exactly the stated ones. `lemma1.py` builds the written construction for
every pair, m ≤ 40 (2,449,940 trees, all graceful and holding both edges). Smallest sizes: {0,e},{e,L} from m = 4, the
other two from m = 5.

**Theorem B.** By reading: step 2's split of four or more old pairs is complete (if some pair has three partners in
other classes, three links; else two classes of two, a loop of four), and the exceptional graph is disjoint paths
(chain of five, single links). m ≥ 2s+6 is used only there (R(δ) ≥ 4). m ≥ 3s+3 is used in step 3, both for the
existence of y at j = s+1 and for the contradiction m ≤ 2s+j+1. For s = 0, 2D ≤ 2, so D = 1. Step 5 is right.
`steps.py`: step 2's graph for m ≤ 40 and the two counts for s ≤ 3. `rules.cpp`: **all** φ for m = 3…15 and every
s ≤ ⌊(m−1)/2⌋: only shifts and mirrors below the wall, others at it. This includes the seven left-over sizes.
x → 3x mod 11 is among them. `sides.cpp` agrees with the two-sides observation (m ≤ 9). The "fails at the wall" gap
argument and section 5's x → ax mod N are right.

**Theorem C.** By reading: both directions, the mirror case, s < m (twice: same-side new nodes, and v to a low node),
(3) for i = 0. In the mirror case v cannot be on 0, which agrees with (3). `thmC.py`: every graceful tree with n ≤ 10
and every way T′ sits on an interval (46,217 cases) satisfies (1) to (3); the converse for s ≤ 6, m ≤ 7 (17,617).

**Not checked:** section 6's `glue` numbers (331 of 423), and the I1, I2 counts of section 7.
**Author's programs:** consistent with the above. `rules2.cpp` counts any constant step as "shift/mirror", not only
step ±1; no such rule exists below the wall, so the results are unaffected.

## Rebuild

`python3 -B thmA.py`, `lemma1.py 40`, `steps.py`, `thmC.py`; `g++ -O2` on `pairs.cpp` (`BIN 12`), `rules.cpp`
(`BIN m s`), `sides.cpp` (`BIN m s`), outside the repository. All run in under 9 minutes, one process.
