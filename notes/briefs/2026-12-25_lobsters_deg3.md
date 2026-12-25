# Brief: from caterpillars to lobsters with at most 3 edges per node

**Target served.** Option A (`notes/target.md`): at most 3 edges per node, the slots Conjecture (README §41).
Caterpillars were its first unit and now have theorems (README §42: every node, every place, for n ≥ 14,000 in
class C; the one-ahead and two-ahead classes from 14 and 16 nodes; A′-26; N). **This unit:** the next class out,
lobsters with at most 3 edges per node (a spine, and at each spine node at most one branch that is a leaf or a
path of 2 nodes; at the two spine ends up to two).

**What is known (hits of the search).** Luiz 2018 thesis, Ch. 4 (our notes: `notes/literature_luiz_thesis_25dec.md`):
Thm 4.4, lobsters with maximum degree 3 without Y-legs and with at most one forbidden ending have an
α-labelling, by blocks along the spine with Kotzig's joining rule and ONE fixed place per block end; Conjecture
4.2, Question 4.3, Questions 7.2, 7.3 are open there (state them exactly from our notes file before starting).
Thm 4.13: strongly-α iff the contree has a balanced bipartition and an α-labelling (doubling). Own notes: README
§34 to §35 (spine, branch, lobster vocabulary), §39 (Theorem J, Corollary V), §41 (slots), `src/deg3` (row 191),
`LITERATURE.md` (Bermond's lobster conjecture; Morgan 2002; Mishra and Panigrahi; Brinkmann et al. Question 6.2.1).

**Missing step, exactly.** A position statement for lobster pieces that plays the role A′ and N play for
caterpillars: for a lobster piece (max degree 3), which places can its two spine ends take? Our caterpillar method
carries RANGES of places where Luiz carries one; the question is whether ranges survive legs of 2 nodes.

**What to do.** (1) Coarse scan first, expected answer written before the actual one: for all lobsters with max
degree 3 at 12 to 26 nodes (then samples to 60), which nodes take which places of their side in α-labellings;
which lobsters have no α-labelling at all (Luiz's forbidden endings and Y-legs: do they account for every
failure?); the analogue of N (a spine end takes every place) and of A′. (2) If an end statement survives,
find its cut lemma in the style of `notes/proofs/aprime26_25dec.md` §5 and say what base it needs. (3) Say which
of Luiz's open questions the scan answers or bears on, as Observation with the bound.

**Ends the attempt if:** spine ends of lobster pieces take only a bounded number of places as n grows (then ranges
do not survive and the method is Luiz's), or failures of α are not explained by a finite list of local shapes.
**Tables.** Scratch store first; put the census there (tree names and counters only, nothing personal).
**Own lead.** A fifth. **Size.** One usage window, at most 3 subagents; at the limit stop and report. Output
`src/lobster/SCAN.md`, programs there, one picture for the author (plain vocabulary: spine, branch, leg, node,
place). No sum masks or packed words above 64. No novelty claim.
