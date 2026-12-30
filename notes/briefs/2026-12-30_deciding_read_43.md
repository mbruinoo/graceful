# Brief: deciding read of the later §43 pages (30 Dec 2026; the acting helm's order; one session, the stronger model)

An earlier deciding read by the stronger model covered only the first two theorems of README §43.10. Everything added later had Sonnet readers. This is the deciding read: it needs the stronger model. **Your job is to break them.**

Pages, in README §43.8 to §43.10 (each has its proof file and referee reports linked there):
* the later sharpenings of 43.8 and 43.9 (`long_arms_short_B_29dec.md`, `long_arms_4_B_29dec.md`);
* page twelve (`long_arms_12_B_29dec.md`), the top junction (`top_junction_B_29dec.md`), page fifteen (`long_arms_15_B_29dec.md`), page sixteen (`long_arms_16_B_30dec.md`, with the 300·8^H bound).

**Order: the most used lemma first** (find which lemma most later pages rest on, say so, and attack it before anything else; a gap there is reported at once, before going on). Then page by page: every case line, every inequality and constant, every "by symmetry", that hypotheses of a quoted lemma really hold where it is used. Test by your own programs where small cases exist; do not read the authors' checkers first.
Scope: break, do not rewrite. 43.11 is not in scope. A gap is recorded with the smallest case you can give.

Write `tools/meet/referee/deciding_43_later.md` (check it does not exist): **one verdict per page** (stands / small repair / does not stand) with reasons, and what you did not check. Edit nothing else; no status is yours to set. At most 4 threads, no single wait over 3 minutes. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; contact nobody; create no sessions. From 88 percent of weekly usage new work stops; you will be told if you must stop early, so push the report after each page.
Report ONCE to the deputy session with send_message, under 120 words (earlier only for a gap in the most used lemma).
