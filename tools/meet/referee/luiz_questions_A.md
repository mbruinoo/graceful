# Referee A: Questions 7.2 and 7.3 of Luiz's thesis (26 December 2026)

**Verdict: stands with repairs.** The translation in §2 of [the note](../../../notes/luiz_questions_26dec.md) is right, and
README §43.3 answers both questions with yes for every tree they ask about. The repairs are to wording and missing
sentences; none touches the argument. The answer rests on §43.3, which I did not referee again. Whether the 2019 article
by the same authors already contains it is **not known**: I could not open that article.

Read by an AI model, from the page images of the thesis (pp. 91, 92, 93, 161) and the verified transcription (pp. 90 to
94, 107 to 109, 160 to 162). Image and transcription agree on every definition and question used here.

## 1. The definitions, compared

| Thesis | Note | Agree? |
|---|---|---|
| Spine: a path as long as the diameter | a longest path | yes |
| Legs: "the non-trivial connected components obtained by removing the edges of its spine"; 1-leg, 2-leg, Y-leg are the path of 2 nodes, the path of 3 nodes and K₁,₃, each **counted with its spine node** | `L`, `P`, `C`, counted without the spine node | yes, the same pieces; "non-trivial" is missing (repair 1) |
| Forbidden endings (p. 92, Figure 4.4): 2-leg at v3 with v2 bare or in a 1-leg; 2-leg at v4 with v2 and v3 in 1-legs; and the reflections | starts `0P`, `LP`, `LLP`; finishes `P0`, `PL`, `PLL` | yes; at most one per end, so "two forbidden ends" means one at each end |
| ℱ (p. 91): from trees "with 4k vertices, all with odd degree, by subdividing each edge" once | the same | yes |
| Theorem 4.4 (p. 92): Δ = 3, no Y-legs, at most one forbidden ending; no lower bound on the size | the same | yes |
| Question 7.2 (p. 161): at least 15 nodes, Δ = 3, no Y-legs, two forbidden ends, not in ℱ | the same | yes |
| Question 7.3 (p. 161): at least 15 nodes, Δ = 3, with Y-legs; **ℱ is not excluded in the text** | the same, and the note deals with ℱ | yes |

I read Figure 4.5 (a) to (d) again from the page: `0P0L0PPLL`, `0P0C0P0LL`, `0P0P0P0LL`, `00PP0P0LL`, with 2, 1, 1, 0
forbidden endings. All four match the captions. The note tests (a), (c) and (d).

## 2. The attacks

**Is ℱ exactly our family?** Yes, among lobsters with at most 3 edges per node. The note says "a lobster only if that
tree is a caterpillar" without a reason. The reason: if T′ is not a caterpillar, it has a node with three branches that
each contain a path of 2 nodes. After subdivision each of these is a path of 4 nodes. Deleting all leaves twice still
leaves three branches at that node, so the tree is not a lobster. Conversely, let T′ be a caterpillar with all degrees 1
or 3 and i nodes of degree 3. It has 2i + 2 nodes, so 4k nodes means i = 2k − 1. Subdividing gives `(0P)^i 0` with i odd,
on 8k − 1 nodes. K₁,₃ (k = 1) gives `0P0` with 7 nodes, below the bound of 15.

**Do the five small exceptions fall under the bound?** They have 8, 9, 10, 10 and 12 nodes, so neither question asks about
them. They are the trees of Figure 4.2 with those sizes (tested by program: `0PL`, `0CL`, `00CL`, `LCL`, `0PCL`).

**Does §43.3 cover every tree asked about?** Yes. It has no condition on bare stretches and it includes `C`. The longest
path argument in §2 of [the proof](../../../notes/proofs/subcubic_lobster_alpha_26dec.md) works for any longest path,
and my program found no lobster that is not a word.

**Spine choice.** It does matter for the thesis's classes: 3,064 of the 45,110 lobsters on 4 to 20 nodes change class with
the longest path chosen (for example `0PL` = `0C0` = `LP0`). It does not matter for the answers. An α-labelling belongs to the
tree, and every tree with at least 15 nodes outside ℱ has one. For ℱ I checked that no longest path gives a Y-leg or
fewer than two forbidden endings, to 20 nodes. By hand: in `(0P)^k 0` two longest paths differ only by swapping, at the
first or last `P`, two paths of 2 nodes, so the word is the same.

**Is Question 7.3 possibly false because of ℱ?** No: a Y-leg has two neighbouring nodes with 3 edges each, and no member
of ℱ has such a pair.

## 3. The program

[`work_luiz_A/luiz.cpp`](work_luiz_A/luiz.cpp) uses none of our words to make the trees. It grows all lobsters with largest
degree 3 leaf by leaf. On each it takes every longest path, finds the legs as components, and counts forbidden endings. It
tests ℱ by undoing the subdivision. It searches for an α-labelling and tests each one found. Only then does it compare
with our words.

| Nodes | Lobsters, largest degree 3 | in ℱ | no Y-leg, at most one forbidden: all / without α | no Y-leg, two forbidden, not in ℱ (Q 7.2): all / without α | with a Y-leg (Q 7.3): all / without α |
|---|---|---|---|---|---|
| 4 to 14 | 919 | 1 | 722 / 0 | 32 / 2 | 244 / 5 |
| 15 | 824 | 1 | 594 / 0 | 20 / 0 | 276 / 0 |
| 16 | 1,595 | 0 | 1,092 / 0 | 40 / 0 | 586 / 0 |
| 17 | 3,035 | 0 | 1,990 / 0 | 69 / 0 | 1,201 / 0 |
| 18 | 5,862 | 0 | 3,661 / 0 | 127 / 0 | 2,488 / 0 |
| 19 | 11,222 | 0 | 6,698 / 0 | 226 / 0 | 5,057 / 0 |
| 20 | 21,653 | 0 | 12,321 / 0 | 415 / 0 | 10,313 / 0 |
| **15 to 20** | 44,191 | 1 | 26,356 / 0 | 897 / 0 | 19,921 / 0 |

A tree whose longest paths give different classes is counted in each of them.

* ℱ and `(0P)^k 0`, k odd: 0 differences on all these trees; also 0 for every k from 1 to 60 (members and non-members).
* The set of trees from words equals the set grown by leaves at every size.
* Lobsters without an α-labelling: the five trees, and `0P0` and `(0P)^3 0`. Nothing else, 0 left undecided. For these
  seven the search ran to the end.
* Every lobster of Theorem 4.4's class has one (as the thesis proves), including the small ones.
* The note's two examples were found and tested again by its own functions (18 and 16 nodes). The drawing was not remade,
  because this machine has no matplotlib.

Status of these counts: **Observation**, one program, n ≤ 20.

## 4. Was it already answered?

| Source | What I could read |
|---|---|
| Thesis 2018 | Poses both questions as open (p. 161). Says (p. 92) that Question 4.3 is open even for lobsters |
| Luiz, Campos, Richter 2019, [Discrete Appl. Math. 268, 137–151](https://doi.org/10.1016/j.dam.2019.05.004) | **Search summaries of the abstract only.** They give the class of Theorem 4.4 and the results on perfect matchings, and do not mention Y-legs being allowed or two forbidden endings. Text and closing remarks **unread**: the network here refuses the hosts |
| Brinkmann and others 2012, [DMTCS 14:1](https://dmtcs.episciences.org/569) | **Not opened.** Through the thesis (p. 91): all trees with largest degree 3 to 36 nodes were searched, and the only ones without an α-labelling are those of Figures 4.2 and 4.3 |
| Later papers | Three web searches found no answer. I could not see a list of papers citing the 2019 article |

So the abstract suggests that the article proves what the thesis proves, but that is not evidence about its closing
section. The thesis says (p. 162) that an article with the results of Chapter 4 was already submitted.

## 5. Repairs

1. §1 of the note, legs: say "what is left, apart from single nodes", and that the thesis counts the spine node in the leg.
2. §2, ℱ: add the reason why T′ must be a caterpillar (§2 above).
3. Add what was known: by the search of Brinkmann and others, quoted on p. 91 of the thesis, both answers were already yes
   for 15 to 36 nodes. What §43.3 adds is all sizes.
4. Add the sentence on the 2019 article to the note itself. At present only README §43.3 says that it is unread.
5. "Not yet refereed" in the note and in README §43.3 can now point here.
