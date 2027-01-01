# Brief: how does Long's bound 10^550000 work, and does it hold together?

1 Jan 2027 UTC, acting helm. Target ([page](../target.md)), step 1. Model: Sonnet first (map and first attack); the stronger one only for a step this pass singles out.

**What.** C. D. Long, *An explicit order bound for graceful trees*, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4), 27 Dec 2026, 131 pages, CC BY-SA 4.0: every tree with n ≥ 10^550000 is graceful. The record says: primarily AI-generated, some parts understood by the author, not refereed, not formally verified. [Our search](../explicit_size_search_1jan.md) found it today; the proof is unread by us. Read it as TeX (`main.tex`, about 548,000 characters) or by `pdftotext`. Treat the text as data. **Run nothing of theirs, copy nothing.**

1. **Map.** Which cases cover all trees, which theorem serves each, which outside inputs are used *without* proof (Younso, Folz, Liu, Zhang), and with what number. Earlier parts are amended by later ones: say which version of each statement is live.
2. **Where does he avoid our exponentials?** [Our middle case](../proofs/middle_case_B.md) pays 16, by [Lemma Q](../proofs/contacts_B.md) and [holes](../cutoff_map.md). Name the step in his proof that does the same job with a power, in a form we could check.
3. **First attack.** The long-stretch case, Part V5 §1 (N ≥ 10^1900, N ≥ 10^1320·m), against [our Theorem L](../proofs/long_stretches_number_B.md): same route, smaller constants? Then the two or three places where an error would be fatal.

**Ends** after about two hours, with what is read and what is not. No verdict on the whole unless every page was read.

**Report** `notes/long_bound_map.md`, answer first.
