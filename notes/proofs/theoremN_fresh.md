# Theorem N, fresh reader (2 January 2027 UTC)

## Verdict: passes

The argument of [`theoremN_B.md`](theoremN_B.md) gives the theorem with A = 10^8831 as stated: in a tree with N edges and m stretches, N ≥ A·m, every node that is no leaf can carry 0. I read the whole page, not only the lines marked new, and opened [L](long_stretches_number_B.md) at every quoted place. I found no gap in the argument.

Three printed inequalities are false. In each case the weaker form that the proof uses is true with the constants as chosen, so nothing else changes. They should be corrected on the page (S1 to S3 below).

I am an AI reader, had not seen the theorem before, and took L (Proved) as given. I formed this view before opening any earlier program or referee A's report.

## To correct on the page

| | line | printed | what is true, and why it is enough |
|---|---|---|---|
| S1 | §6.4, (H4); again in §6.5, (H4) | t/w ≤ N/(6.3k) ≤ h; "at most N/k ≤ h" steps | **False:** k ≤ 10¹¹u and N ≥ hu/γ give N/k ≥ 10¹⁹h always. True: N/k ≤ 1.02hu/(γ·3·10⁸u) ≤ 3.4·10²¹h ≤ Hh, as H = 10²². Lemma C asks exactly "at most Hh direct steps, started at t ≤ Hh·w". After T there are at most about N/(14k) ≤ 2.5·10²⁰h steps, before T at most h/10. Path lengths use 8Hh, so they stand. The pass count in §6.4 (at least N/(21k) ≥ 10⁵h) already uses the right size |
| S2 | §6.4, *Costs* | 7m edges at σ+2Ju each "add to at most 2mu/γ" | **False:** J = 10²⁰⁶ is far above 1/γ = 10³⁰, so the last gap dominates and the sum is about 14Jmu. True: 14Jmu ≤ 14(J/B₀)u² ≈ 10⁻¹⁶⁰³u², far below θ²k²/100 (θ² = 10⁻³⁸², k ≥ 3·10⁸u). The conclusion stands. The same replacement serves "small as in 6.4" in §6.5: 2d₀(σ₁+2Ju) is at most about (10²⁰/h)k² |
| S3 | §4, *Spans* | 4·10⁷ ≤ r | r = ⌊τ/(256Λ)⌋ can be 39,062,500 at τ = 10¹⁰Λ. Only r/2−4 ≥ r/4 is used |

Reader B's `constants.py` compares the right forms for S1 and S2 (with Hh, and with 2J); only the text is wrong.

*Wording.* §6.3: the parity change may have to lower the offset, so y\* can be up to Λ/8 below N/4; nothing notices.

## The places named in the brief

| place | verdict | what I checked |
|---|---|---|
| **new 2**, §5.3, choice of k | sound | The leaf is placed last, so S₁ and all other sums are fixed before k is chosen. Neighbouring candidates move it by 6k+6, and 6k is far above 2g+1, so one old sum spoils at most one. The first 10¹³ candidates raise k by only 3·10¹³, so the move is at most 2·10²⁰u < Λm_O. For m_O ≥ 2·10¹² the sum is above all others: 6Λm_O−3Λ > P₀ = 10¹³Λ. Below that there are at most m_O+22L+2 < 10¹³ other sums. If the stretch has more than one edge there is no new sum yet, and its inner nodes are placed later. No leaf above P₀: m_O = 2, u and v neighbours, S = z = k(k−1); gaps between allowed z are about 6k ≈ 15f, far below f² |
| **new 4**, §3.1, long against connection | sound | No circle: long stretches, x and the inner piece do not use f; then m_O, then f, then A or B. A long stretch off the way loses at most 2f+10L+3 edges (one edge if it starts at v–u), so at least Kh remain. On the way to x it may be used up or become short, which is allowed. In regime II the whole low part takes less than h edges of it, so every long stretch stays a connection and c exists |
| **§3.1**, read slowly (the corrected sentence) | sound | Start B in the first case: the zigzag ends before x as d > 6f² = z; the climb needs at most 10L+2 edges, and after x it is in an arm that holds a stretch of at least 2Kh. In the second case 7f² ≤ 1.9·10⁻⁴N (I) or ≤ h/2 (II) |
| **§5.1**, read slowly | sound | A leaf piece beyond x exists and lies below a long stretch that no arm or climb can cross; u is not in it, since start B has x ≠ v. On a single way the last long stretch keeps at least N/2−N/1000 once it is reached. v has a second branch, so m_O ≥ 2 |
| **room in §6.4** (M2) | sound | Places: σ/(5E)+6m. Sums: the lower end of a short-stretch edge lies in an interval of length σ/20+2Em, so σ/(5E)+16m; continuation edges of different steps have sums in separate windows 2T+(2i−1)σ+[0, σ/5]; e+y\* is one. Total times 2g+1 is far below σ/50. The short stretches, placed earlier, have sums far below e+y\*, since T and KhEm are tiny against N |
| **(H2), (H3) in §6.5** | sound | W(b₀) = q₀²−d₀(d₀−1)/2, and d₀/k ≤ 1/h gives (H3) at b₀. Below an exception each unit of t adds at most a to W, so a layer changes w by at most 3a ≤ 1.5k/h+12 ≤ θ²w/2. At the end U = F+k′, k′ = r₁−d₀, F = V₁+d₀, and the 2d₀ fixed marks lie among the last 2r₁ places |
| **M3**, §3.5 | sound | A hanging edge i′+P₀+q′ near a given sum has q′ in an interval of length about P₀, so at most 2·10¹³+4 of them. Both parities of offset remain |
| **new 1** | sound | First widths are at least 0.7f ≥ 10¹⁸¹⁵. Every use of Lemma I has n ≥ 10¹⁸⁰¹ |
| **new 3** | sound | The lowest new end of a round is the place V+r that completes the first block; its path has two edges. As r₁ < k there is a last round |
| **new 5** | sound | Low principal nodes are at most (those above P₀)+4, which gives m_O/3; the "one child less" costs 1 |
| **new 6** | sound | Only leaves have 2−deg > 0; S ≤ 6·10¹²u² needs m_O ≥ 2 |
| **new 7, new 8** | sound | All numbers of §2 recomputed; 2h₀(h₀+B₀)/γ < 10^8831 |

**§6.1 to §6.7 as a whole: sound.** I derived these again: the round (sums 2V to 2V+4r+1), r² = V+C, the degree counts on X and on Y with e–i, U−V = k−1+∆, (I4′), the equal numbers of free places, and W = S−2t+e and then S−y\*. Likewise the parity chain y\* → V → V_in → C, the exact place of the 2k inner ends (the lowest is y\* = V+p), the sums of the p joins, and the alternation outer–inner in c. Equally many outer and inner auxiliary paths are left (k−s₀ each). The special connection needs no extra length: its lower path ends at e and the rest is handled as in L.

## Attempts to break it

| attempt | outcome |
|---|---|
| m_O = 2, 3, 4 in regime I | fits. For a path with v inside, start A with d = 0 gives W(t) = t. For small m_O the lower bound for S comes from u or an arm (S ≥ 6f²), and only the first line of (W1′) is needed |
| m_O = 2, 3, 4 in regime II | cannot occur: m > 10²⁶⁰³ there |
| v next to the cut | the way from v to a is empty and nothing is taken off S; or a = v, which has another neighbour |
| one leaf outside | only u can be it; treated in §5.3 |
| both parities of N | n₂−k is even for either, since ∆ ≡ N (mod 2); C is made even by one offset |
| d₀ = 32 | cannot occur: in regime II k ≥ 3·10²²h, so d₀ is above 7·10²¹. The bound is true with much room |
| special connection nearly used up | cannot occur in regime II: the low part takes less than h of at least 2Kh edges |
| largest childless node is the lower end of c | no circle: its offset changes S and y\* by the same number, while e is placed later and does not enter (I4′) |
| a = 2, b = 1 with a path at the middle node | by full search for paths of 0 to 4 edges, the middle node cannot carry 0 without the path and can with it; the far end never can. This agrees with §1 |

## What is quoted from L with a change

* **Lemmas I and 2:** unchanged; only k and the widths must be large.
* **Lemma C with H = 10²², D₀ = 10²⁵, D = 10³³:** L's proof gives this form. H, D₀, D enter in the merging of §5.3 (6H/D₀ = 0.006), in the resting of §5.1 through (H4), and in the lengths of §5.5 (2D₀h+8Hh+20). Fixed places may be any for which (H1) to (H4) hold, so a low part is allowed.
* **(I1), (I2), (I3):** identities. In (I2) the far end y\* of e–i lies above every t used, so it enters only through the cost of its edge.
* **§6.5 without "k ≤ 128h", and with the larger piece inside:** allowed. The clause only bounds 4l (now 4l ≤ 1.1·10²¹h ≤ Hh); "smaller piece" is used only for the outer spans, which are proved anew.
* **§6.6 with short stretches up to 2Kh edges and K = 10¹⁶³:** 50g(K+L²)m < Em/2 holds. The last gap needs Ju ≥ J₀(2+36θ)w, which is why J is 10²⁰⁶.
* **§7:** N ≤ Dkh, at least 10⁵h passes, K/H′−2 ≥ H′. Pairs at once are in fact at most 2·10⁻⁹⁶k; the page prints 10⁻⁹⁵, on the safe side.

## Programs, and how independent they are

**§8 of the page overstates the independence of reader B's programs.** It says they were "written from this page". By reader B's own later statement they were largely written before the page's text and after earlier programs had been opened, and `join_trades.py` extends L's `join_exceptions.py`. The correction now in §8 covers the joining program only. So count them as tests by the same hand, not as a second set. The proof does not rest on them. I ran them once after my own reading: all pass.

[My program](check_theoremN_fresh/) (`run.sh`, 7 seconds, standard library) was written from the page after my reading by hand. I had by then read reader B's `constants.py` (not the code of the others), so my part 1, the constants, is not blind; S1 to S3 were found by hand before that. What it shows is an **Observation**:

* S1 to S3 and their replacements, in exact fractions;
* starts A and B for f = 5, 8, 12, ten values of d (0, 1, 2, 3, 7 and larger, both parities), side stretches at v, x, u and elsewhere. The squares are a cover on exactly the first free places and sums. Formula (W) equals W from its definition at 72,573 heights. W is at least 0.85f² (A) and f² (B) from the squares to P₀;
* (I3) for 8,360 triples;
* rounds to state k and the meeting for k < 40 without exceptions: lengths 1 to N once each, and i on a path of two edges. The outer opening is represented by its set of sums only;
* the two-star example.

*Not tested by me:* the cover (Lemma C), the bands and windows, trades, exceptions in the inner opening. For these I rely on the written argument, which I checked by hand.
