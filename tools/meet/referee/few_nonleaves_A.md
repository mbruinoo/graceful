# Referee A: nearly all leaves, with a number (1 Jan 2027 UTC)

Page read: [few_nonleaves_number.md](../../../notes/proofs/few_nonleaves_number.md), Theorem F, n ≥ 10^400·q. Brief: [here](../../../notes/briefs/2027-01-01_few_nonleaves_referee.md). One AI reader, new to the argument.

## Verdict

**No gap found.** Every step of §§2 to 8 was followed by hand, and the constants fit. §5.3, which no program had run, now has one: it carried the placing through on 24 trees of nine shapes, and its ordering rule turned out to be needed. The averaging step (§5.5) is right, and every load is held at once. Ready for reader B after the repairs below, of which one is a wrong sentence about credit and the rest are wording.

## To repair

1. **Credit (§1) is wrong as written.** It says "Ours: all constants". Most are Folz's, with the same values: Λ = 10⁴·2¹²⁰, 2⁶⁴, height 41, 9970F, the 5000F, 1000F and 1100F choices (§2); 100Λq and 3Λq (§3); λ = 10¹⁶, a₀ = 11S/8, T = 1024S, all windows of §5.2 and §5.3, 10⁻¹²µ, 5000µ, 3·10⁶µ, 10⁷µ (§5); Z = 10⁷(ν+I+1) (§6); 10⁶r³, 10⁵r³, 100r²W, 110r³ (§7). Ours are the ones his limit argument leaves open: J, B, K, δ, D, the values of the bounds on k, L, W/µ and r, and the costs that follow. The sentence should say that.
2. §2.3 gives no numbers to the *other* children of the root when the height is at least 17. Add: in (2F, 3F), with the rest. (§2.6 then covers them. Folz says so; the program does it.)
3. §5.3, step 1, settles in silence what Liu calls the main difficulty (below). Add a sentence: each group is used up to *its own* smallest pile, so no common lower bound for the piles is needed, and no factor log n is lost.
4. §6.3, step 1: say how groups are shared among the four remainders e: deal out the units first, then sort by d within each e.
5. §6.3, step 1, second case leaves out the term −9Λq. Harmless: it is below 10⁴², against 10⁻⁸⁷N ≥ 10³¹²q.
6. §6.3, step 3: "the margins keep [y, y+µ] inside" uses 4µ < S. True by (3); say it.
7. `constants.py` and `ends.py` cite sections by an older numbering ("4.2", "4.4", "Section 4").

## The attack, section by section

| § | result |
|---|---|
| 2.1–2.5 | Holds. Lengths of all three moves and both signs of the connection checked; debts can be assigned so that d ≠ p also for ℓ = 1. |
| 2.6 | Holds. The list of possible identities is complete (slopes 1, 1, 1, 2, 3, 3/2, 3/2; for both signs). The count "fewer than 1600σ" also covers ratios among the 7 new forms, as σ ≥ 14; for small trees there is far more room than needed. |
| 3 | Holds. The four cases exclude each other and cover everything; P+t and P−t are not displaced lengths; 3E+1 is exact. |
| 4 | Holds. With N ≥ 10^400·q/2 and neither lemma applying, q itself must be huge, so small q never reaches §5. |
| 5.1–5.2 | Holds. All ranges rechecked, also where small scales meet large ones. |
| 5.3 | Holds; see below. |
| 5.4–5.5 | Holds; see below. The count "as many inputs as outputs" is right: on the whole grid the ends hold one input more than outputs. |
| 5.6 | Holds. The largest cost is nearer 2.2·10⁸⁰ than the stated 2.2·10⁸¹. |
| 6.1 | Holds. In the edge move only 1, 1, 2; 3, 3, 6; 16, 16 can clash, and none is an identity. |
| 6.2–6.3 | Holds, with repairs 4 to 6. Each donor repairs at most one hole for each e. |
| 7 | Holds. Hall's exchange ends; both parity conditions survive each block; every square meets the staircase; at most 6 of the 10 leaves are used before repetition. |
| 8 | Holds: 10²⁴⁰ + 2.2·10⁸¹ + 10¹⁷ < K. |

### §5.3, by program

[`place_A.py`](work_few_nonleaves_A/place_A.py) runs §4.3, §5.2 and §5.3 as one piece.

*Kept:* the order of the steps, both grids, the remainders mod 12, and all windows in units of s, S and T except the two widened ones.
*Scaled:* S = 2²¹; T = 32S in place of 1024S (the least power of two with R above 1.41T); three suppliers for each window; µ = 10; three groups; the windows for d and for the extra nodes of depth z widened to about S/400 and S/90.

*Trees of non-leaves:* path, star, random, binary, spider, caterpillar, two kinds with many sites at few nodes, legs of 40; 8,000 to 60,000 nodes, 3,000 to 54,000 sites, unequal piles. *Checked each time:*

* the smaller tree of §4.3, with its colours, its size and property (2);
* all numbers different, all lengths different, each in its row of the table;
* every deficit up to 3T/2 paid once on both grids;
* at most nine, later two, earlier neighbours of an extra node (never more than two occurred);
* fewer than 2p closed nodes; components of at most L nodes, each node with at most one closed neighbour;
* the balance of inputs and outputs used in §5.5, on each grid.

All 24 runs passed.

*Controls* (µ = 150, narrower z window, 12 trees each): as written, 12 of 12 pass. Without "increasing z, low places up, high places down", all 12 fail with a repeated length. Dropping "≡ 3 mod 12" did no harm in 12 runs; by hand it is needed only against u and x.

*Not covered:* the scaled run stops after §5.3. It does not continue into §5.4 and §5.5, where about 4R tasks would each need a site of their own. That join is checked by hand and by the balance above.

### §5.5, averaging

* *Is every component placed whole?* Yes: one z for each component, and its two colours get z and 1−z.
* *Is every load held at once?* Yes: one failure bound is summed over two lists, two grids and all values of ρ, and it is below 1 (3.6·10¹⁴⁹/h with h ≥ 10¹⁵¹). Independence is used only between components.
* *Largest component, or very many equal ones?* Both are inside Σ|C′|² ≤ Lh. Equal components are the worst case for that bound.

[`averaging_A.py`](work_few_nonleaves_A/averaging_A.py): J = 4 and 10, L up to 40, h just above 18LJ³; all components equal, all equal stars, or one of size L with the rest single. In 1,440 random choices the worst error was 0.64 of the allowed 3.2h/J. So a random choice works every time here, not only some choice.

## Small truth and extreme trees

* **Lemma 1**, [`lemma1_A.py`](work_few_nonleaves_A/lemma1_A.py), written from the text alone: with the true constants, 160 rooted trees of ten shapes, 2 to 1,000 nodes, all correct; short forests reached the full height 41. Smaller constants: F = s·2^e with e between 1 and 41 was enough, on trees up to 3,000 nodes, in place of 120. (The star at 1,000 nodes and more needs a little more than this scan allowed.)
* **Lemma 2**, [`lemma2_A.py`](work_few_nonleaves_A/lemma2_A.py), with a small searched numbering in place of Lemma 1: 840 trees with q = 2 to 11, all graceful; cases (a) 411, (b) 393, (c) 22, (d) 14. The tree of non-leaves was a path, star, random, binary or double star. The other piles were empty, equal to the large ones, mixed, or one leaf short of the large ones.
* q = 1 is a star. For q = 2, 3 the theorem falls under Lemma 1 or 2 (see §4 above).
* One pile just under each threshold of §4: the two sides of each threshold overlap, so nothing falls between the cases.
* The writer's `run.sh` was run again: all six programs pass, in 57 seconds.

## Folz and Liu (read only; nothing run or copied)

**Folz §§9 to 12:** no condition there is missing here. He asks µ ≥ 64 in the walk lemma; the page asks µ ≥ 1, which is enough for its argument, and has µ > 10¹⁰⁰. He states 4µ < S (repair 6) and the numbers of the root's other children (repair 2). His rounding for each type of component is what §5.5 replaces, and the replacement gives the same conclusion with a smaller error.

**Liu** ([arXiv:2612.24069](https://arxiv.org/abs/2612.24069), Theorem 1.1, n ≥ 10^1500·q; introduction and §§11, 12 read, the rest only looked through): same statement, larger number.

* *Many sizes of pile.* Liu's main difficulty: with one common lower bound for all piles a factor log n can be lost. The page avoids it, since the groups are the heaviest sites and each is used up to its own size, but never says so (repair 3).
* *Small numbers in Lemma 1.* Liu shows that keeping all numbers above a linear bound costs a logarithm for a path. The page lets the early parameters be small (G_i = iF/ℓ), so it is not affected.
* *Parity.* Liu fixes it before numbering; the page fixes it at the end with three leaves (§7.1). That is enough, as the donor at offset 1 is there.

Liu's proof was not checked.
