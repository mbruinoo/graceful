// throat.cpp: a throat is a gap that every bracket passes over; it lies in the bracket of length 1, and there is at most one.  Hang y at the throat on a dot w beside it.
// Checks: (a) every leaf other than w that peeled alone still does; every pair without w that peeled still does; y peels alone (violations must be 0).
// Counts, by size of S: rooted (S, v, w), j >= 2 spares in S, with a line having the throat beside w; with a universal one.  And (T, v, y) reached by a throat step from a universal line.   usage: ./throat MAXN
#include "bl.h"
struct R { string t; int j = 0, f = 0; };
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); seed(S); atomic<long> steps{0}, bad{0}, kept{0}, sym{0}, wpair{0}, other{0};
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T, T2; vector<int> lf, l2; vector<Pred> P, P2; vector<u8> fl; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); T.dfsh(0, -1); leaves(T.AD, m, lf); preds(x, m, lf, S, P, fl); bool U = isU(T, lf, P); it.second = 8 | U; int j = 0; for (int y : lf) j += T.AD[y][0] == 0;
        bool all = true; int g = x.a[1] + 1; for (int d = 1; d < m; d++) all &= x.a[d] < g && g <= x.a[d] + d;
        for (int w = 1; w < m; w++) { auto& r = Q[th][T.marked(w)]; if (r.t.empty()) { u8 lab[MX] = {0}; lab[w] = 1; r.t = lstr(T.AD, 0, -1, lab); r.j = j; } if (all && (w == g || w == g - 1)) r.f |= U ? 3 : 1; }
        if (!all || !U || m == N) continue;
        for (int w : {g - 1, g}) if (w) { L y; memset(y.a, 0, MX); for (int d = 1; d < m; d++) y.a[d + 1] = x.a[d]; y.a[1] = w == g ? g : g - 1; /* y on slot g; old g moves to g + 1 */ int n = m + 1; adj(y, n, T2.AD); T2.dfsh(0, -1); steps++; L t; auto up = [&](int q) { return q + (q >= g); };
            leaves(T2.AD, n, l2); bool ok = cut(y, n, 1 << g, 1, t); bool wp = false; u64 need[MX], have[MX]; int a = 0, b = 0; u32 got = 1u << g; vector<char> single(m, 0); for (int l : lf) if (cut(x, m, 1 << l, 1, t)) single[l] = 1;
            for (int l : lf) if (single[l] && l != w) { if (!cut(y, n, 1 << up(l), 1, t)) ok = false; got |= 1u << up(l); } for (int l : lf) for (int q : lf) if (l < q && !single[l] && !single[q] && cut(x, m, 1 << l | 1 << q, 2, t)) { if (l == w || q == w) { wp = true; continue; } if (!cut(y, n, 1 << up(l) | 1 << up(q), 2, t)) ok = false; got |= 1u << up(l) | 1u << up(q); }
            if (!ok) bad++; for (int l : l2) if (T2.AD[l][0]) { u64 h = T2.marked(l); need[a++] = h; if (got >> l & 1) have[b++] = h; } bool u2 = true; for (int i = 0; i < a; i++) if (find(have, have + b, need[i]) == have + b) u2 = false; if (u2) kept++; else if (wp) wpair++; else sym++; } } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else it->second.f |= q.second.f; }
    if (m >= 5) for (int J : {0, 1, 2, 3}) { long t = 0, a = 0, u = 0; string e; for (auto& q : Q[0]) { auto& r = q.second; if (min(3, r.j) != J) continue; t++; a += r.f & 1; u += r.f >> 1 & 1; if (J >= 2 && !(r.f & 1) && (e.empty() || r.t < e)) e = r.t; } printf("m=%d j%s%d (S,v,w) %ld throat beside w %ld (%.2f) universal too %ld (%.2f) %s\n", m, J == 3 ? ">=" : "=", J, t, a, double(a) / max(1L, t), u, double(u) / max(1L, t), e.c_str()); }
    if (m >= 5) printf("   throat steps so far %ld violations %ld kept universal %ld lost with w in a pair %ld lost to a broken symmetry %ld\n", steps.load(), bad.load(), kept.load(), wpair.load(), sym.load()); fflush(stdout);
    if (m < N) grow(S, m, N); if (m >= 3) S[m - 2].clear(); } }
