# Results of README §42 to §44

One row per Proved statement; n is the number of vertices. Status words are those of `CLAUDE.md`; readers are separate sessions of an AI model. "Computer-assisted" means a finite computation is part of the proof; "hand" means none is (cited theorems may be computer-assisted). "nf" = no such statement found in what we have read. The note is [`note.md`](note.md).

Commands are from the repository root. Those marked † need nine files: from the private scratch store (`SCRATCH_URL`) or from a local copy (`SCRATCH_DIR`, see [DEPOSIT.md](DEPOSIT.md)). All checks at once: `tools/check_all.sh quick` or `full`; what was run and how it came out: [CHECKS.md](CHECKS.md).

## Names: the note, the proof files, the README

| In the note | In the proof file | README |
|---|---|---|
| Theorem 1; Corollary 1.3 | Theorem and its §8, [subcubic_lobster_alpha_26dec](../proofs/subcubic_lobster_alpha_26dec.md) | §43.3 |
| Corollaries 1.1 and 1.2 | §4 and §5, [luiz_questions_27dec](../proofs/luiz_questions_27dec.md) | §43.3 |
| Theorem 2 | Theorem U₂, [surplus2_25dec](../proofs/surplus2_25dec.md) | §42 |
| Theorem 3 | Theorem H-large, [inner_25dec](../proofs/inner_25dec.md) (Conjecture H from 14,000 nodes on) | §42 |
| Theorem A | Theorem A′-26, [aprime26_25dec](../proofs/aprime26_25dec.md); the earlier 8/25 form is Theorem A′ | §42 |
| Theorem B | Statement N, [aprime_24dec](../proofs/aprime_24dec.md) §8 | §42 |
| Theorem 4, letters 0, 1, 2 | Statement T, [lobster_anyletters_26dec](../proofs/lobster_anyletters_26dec.md) | §43.1 |
| Theorem 4, letters 0, 1, 2, 3, and its Corollary | Statement D and §10, [lobster_deg3_27dec](../proofs/lobster_deg3_27dec.md) | §43.4 |
| §5.2, long tails | Theorem, [lobster_tails_26dec](../proofs/lobster_tails_26dec.md) | §43 |
| Theorem 5 | Theorem (23 places), [lobster_middle_low_B_26dec](../proofs/lobster_middle_low_B_26dec.md) | §43.2 |
| §5.3, "an earlier form" | Middle theorem and Part 1, [lobster_middle_26dec](../proofs/lobster_middle_26dec.md) | §43.2 |
| Theorem 6; Rows; A lobster in the middle; Lobsters hung by a spine end; Doubling; A lobster between two trees; Minimal counterexample | Theorems 1; 2; 3; 4; 5; 6; Corollary, [new_trees_B_26dec](../proofs/new_trees_B_26dec.md) | §44 |
| Lemma 1; Proposition 2; Lemma 3 | joining rule; Theorem J ([earlier note](../note_root_positions/note.md)); count mod 2 | §39 for the first |

The words *vertex*, *class*, *bare* of the note are *node*, *side*, *bare* in the proof files.

## §42: caterpillars with at most 3 edges per vertex

| Statement | Status | Proof file | Check command | Kind of evidence | Nearest earlier result |
|---|---|---|---|---|---|
| Evenly leafed words (no 000, no 1111, classes within 2 on every stretch), n ≥ 16: every vertex every place; two such joined by any edge have α | **Proved** (contained in U₂) | [catpos_23dec](../proofs/catpos_23dec.md) | §10 of the file (`check_catpos/`) | computer-assisted; three programs | Rosa 1967; Chung–Hwang 1981 |
| Degree-2 spine vertices all in one class, n ≥ 15: every place, one exception | **Proved** (in U₂ for n ≥ 16) | [sameside_24dec](../proofs/sameside_24dec.md) | in the file | computer-assisted; hand from 96 | Chung–Hwang 1981 |
| U: one class at most 1 ahead, no three marked in a row, n ≥ 16 | **Proved** (contained in U₂) | [wide_24dec](../proofs/wide_24dec.md) | in the file | computer-assisted; hand from 98; base 16–97, three programs | Luiz–Campos–Richter 2020, Thm 16, Conj. 2 |
| A′: n ≥ 28, p ∈ {0,1}, q ≥ ⌊8n/25⌋−3 (18–27: q ≥ 4) | **Proved** (superseded by A′-26) | [aprime_24dec](../proofs/aprime_24dec.md) | `cd notes/proofs/check_aprime && sh run.sh` | computer-assisted; hand from 66 | Rosa 1967 (nf for both ends) |
| A′-26: n ≥ 27, p ∈ {0,1}, ⌊26n/100⌋−3 ≤ q ≤ G−1, unless parity excluded (17–38: q ≥ 4) | **Proved** | [aprime26_25dec](../proofs/aprime26_25dec.md) | `cd notes/proofs/check_aprime26 && sh run.sh` (~50 min) | computer-assisted; hand from 85; base 17–84, three programs | nf |
| N: n ≥ 18, the last spine vertex takes every place of its class; exception 0 1^k | **Proved** | [aprime_24dec](../proofs/aprime_24dec.md) §8 | `check_aprime/run.sh`; `tools/check_all.sh full tB-second` (builds the tables, then `tools/meet/referee/base_A/nbase.cpp`) | computer-assisted; hand from 95; base 18–94, two programs | Rosa 1967 (place 0) |
| U₂: one class at most 2 ahead, no three marked in a row, n ≥ 16: every vertex every place, one exception | **Proved** | [surplus2_25dec](../proofs/surplus2_25dec.md) | §11 of the file; `sh tools/meet/referee/surplus2_A/run.sh build` | computer-assisted; hand from 98; base 16–97, two program sets | Luiz–Campos–Richter 2020, Thm 16, Conj. 2 |
| H-large: n ≥ 14,000, no three marked in a row, any classes: every vertex every place, one exception | **Proved** | [inner_25dec](../proofs/inner_25dec.md) | `cd notes/proofs/check_inner && sh run.sh /tmp/inner` | computer-assisted; about 210,800 exact certificates, found by one search, verified by two checkers | Chung–Hwang 1981; Conj. 2 above |

## §43: lobsters

| Statement | Status | Proof file | Check command | Kind of evidence | Nearest earlier result |
|---|---|---|---|---|---|
| Long tails: spine word with a long 2 0 2 0 stretch, n ≥ 19, one end within 2 of an extreme | **Proved** | [lobster_tails_26dec](../proofs/lobster_tails_26dec.md) | `sh notes/proofs/check_lobster_tails/run.sh DIR` † | computer-assisted; three programs | nf |
| T: letters 012, n ≥ 19, one end within 4 of an extreme, unless excluded | **Proved** | [lobster_anyletters_26dec](../proofs/lobster_anyletters_26dec.md) | `sh notes/proofs/check_lobster_anyletters/run.sh DIR` † | computer-assisted; at least two programs each | nf for places; Luiz–Campos–Richter 2017, Thm 3 (thesis Thm 4.4) (existence) |
| Both ends at least 1,000 from extremes, irregular word | **Proved** (superseded by 23) | [lobster_middle_26dec](../proofs/lobster_middle_26dec.md) | `sh notes/proofs/check_lobster_middle/run.sh DIR` † | computer-assisted | nf |
| Both ends in one class, p < q, regular stretches allowed (p ≥ 16 or 36) | **Proved** | [lobster_middle_26dec](../proofs/lobster_middle_26dec.md) | same as above † | computer-assisted | nf |
| Both ends at least 23 from extremes (17 in one class), irregular word | **Proved** | [lobster_middle_low_B_26dec](../proofs/lobster_middle_low_B_26dec.md) | `sh notes/proofs/check_lobster_middle_low/run.sh DIR` † | computer-assisted; check does not search | nf |
| α for every lobster with at most 3 edges per vertex, except five trees and (0P)^k 0, k odd | **Proved** | [subcubic_lobster_alpha_26dec](../proofs/subcubic_lobster_alpha_26dec.md) | `cd notes/proofs/check_subcubic_lobster_alpha && python3 check.py && python3 five.py` | computer-assisted; 1,044 labellings, closure of 19,619 states | Younso 2026 (graceful, not peer reviewed); Luiz–Campos–Richter 2017, Thm 3 (thesis Thm 4.4) |
| Its corollary: from 15 vertices, no α exactly when parity property (lobsters) | **Proved** | same | same | follows | Brinkmann et al. 2012, Q. 6.2.1 (computed to 36) |
| Luiz's Questions 7.2 and 7.3: yes at every size (from 10 nodes and from 13; 10 reads "without Y-legs" as for some spine) | **Proved** | [luiz_questions_27dec](../proofs/luiz_questions_27dec.md); [referee](../../tools/meet/referee/luiz_questions_onB.md) | `sh notes/proofs/check_luiz_questions/run.sh` | follows from the α theorem above; hand | Luiz–Campos–Richter 2017, Thm 3 (thesis Thm 4.4); computed 15 to 36 (Brinkmann et al. 2012) |
| Every lobster with at most 3 edges per vertex and a perfect matching has α (Conjecture 4.2 of Luiz's thesis, Brankovic and others, for lobsters) | **Proved** | same, §5 | same | follows from the α theorem above; hand | Luiz–Campos–Richter 2017, Thm 3, Cor. 6 (thesis Thm 4.4, Cor. 4.7) (parts of the class) |
| D: letters 0123, n ≥ 22, one end within 4 of an extreme; three named exceptions | **Proved** | [lobster_deg3_27dec](../proofs/lobster_deg3_27dec.md) | `sh notes/proofs/check_lobster_deg3/run.sh DIR` † | computer-assisted; base 22–53 two programs per size (the command covers 41–53), step two programs | nf for places |
| Cut corollary of D (pieces of at least 22 vertices) | **Proved** | same, §10; [referee onB](../../tools/meet/referee/lobster_deg3_onB.md) §4 | none of its own | follows from D | nf |
| Inner nodes, letters 0123, no stiff side: spine vertex with 50 vertices each side takes every place 59 to R − 60; any vertex with 920 each side, 1,455 to R − 1,456; joins from 356 and 533 vertices (not in the note) | **Proved** | [lobster_every_node_B_27dec](../proofs/lobster_every_node_B_27dec.md); [referee onB](../../tools/meet/referee/lobster_every_node_onB.md) | `sh notes/proofs/check_lobster_every_B/run.sh` (~12 min) | computer-assisted (D; a list of 1,020 labellings); the rest by hand | nf |
| Lobsters whose spine vertices carry nothing, one branch of at most 3 leaves, or a leaf and a branch of at most 2 leaves: an α-labelling unless parity property or one of 24 trees of 8 to 14 vertices (not in the note) | **Proved** | [lobster_deg4_one_file_B](../proofs/lobster_deg4_one_file_B.md); [referee A](../../tools/meet/referee/alpha4_onA.md) | commands in §7 of the proof file (table: [lobster_deg4_table](../proofs/lobster_deg4_table/README.md)) | computer-assisted | Younso 2611.01156 (graceful, at most 3 edges per vertex); Question 6.2, part 1, of Brinkmann et al. 2012 |

*Note on the cut corollary:* the proof file first had 26 nodes; the referee's argument for 22 is now in its §10.

## §44: graceful trees by joining at a chosen node

All in [new_trees_B_26dec](../proofs/new_trees_B_26dec.md); check `sh notes/proofs/check_new_trees/run.sh`. No step of the file is machine-only; its inputs from §42 and §43 are computer-assisted.

| Statement | Status | Kind of evidence | Nearest earlier result |
|---|---|---|---|
| Thm 1: class-C caterpillar A joined at x to y of any graceful B (y near an end; always if \|B\| ≤ 2s) | **Proved** | hand | Kotzig 1973 Lemma 5; Chen–Lu–Yeh 1997; Shan–Zhong Thm 2 |
| Thm 2 (i): rows of such trees, sizes of classes suitable | **Proved** | hand | Barrientos–Minion 2019 |
| Thm 2 (ii): rows through lobsters joined at their two spine ends | **Proved** | hand | nf |
| Thm 3: a lobster between a graceful tree and a caterpillar | **Proved** | hand | Panigrahi–Mishra 2009 (unread) |
| Thm 4: lobster hung by a spine end, with its table of places | **Proved** | hand; table tested on all words of 19–30 vertices | nf |
| Thm 5: doubling keeps "every vertex every place" | **Proved** | hand | Broersma–Hoede 1999 Thm 3; Luiz–Campos–Richter 2017, Thm 14 (thesis Thm 4.13) |
| Thm 6: irregular lobster between two trees, both joins far from extremes | **Proved** | hand | nf |
| A smallest non-graceful tree has no large class-C part cut off by one edge (\|A\| ≥ (3N+2)/5) | **Proved** | hand | nf |
