// core.cpp: the reduction by twins.  A line L of (K, v) is M-GOOD when, with F = the dots other than v that carry at least M leaves,
//  (1) every dot of F has a leaf that peels alone from L (one is chosen: call it f-leaf);
//  (2) every other leaf-bearing dot w, up to symmetries of (K, v) that fix each dot of F, has a leaf that peels alone, or in a true pair {l, q} after which every f-leaf still peels alone.
// "strict" drops the symmetries in (2).  Two spares on v exactly, all rest buildable (class A).  Trees are listed by the largest number t of leaves on a dot other than v: M = t is the case that matters.
// usage: ./core MAXN OUTFILE     output line per tree: n tree t(max leaves on a dot) lines universal | M: good strict cond1 for M = 1, 2, 3, 4 (only M >= t; for M > t F is empty)
#include "bl.h"
struct R { string t; int mx = 0; long n = 0, U = 0; long g = 0, s = 0, c1 = 0; };
int main(int, char** a) { int N = atoi(a[1]); FILE* F = fopen(a[2], "w"); vector<SSet> S(N + 1); seed(S);
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 5) par([&](int s, int th) { Tr T; vector<int> lf; vector<Pred> P; vector<u8> fl; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); int j = 0; for (int y : T.AD[0]) j += T.AD[y].size() == 1; if (j != 2) continue; u64 h = T.dfsh(0, -1); leaves(T.AD, m, lf); auto& r = Q[th][h];
        vector<int> cnt(m, 0); for (int y : lf) cnt[T.AD[y][0]]++; cnt[0] = 0; int mx = *max_element(cnt.begin(), cnt.end()); if (!mx) continue; if (r.t.empty()) { r.t = T.mstr(0, -1, -1); r.mx = mx; }
        preds(x, m, lf, S, P, fl); r.n++; r.U += isU(T, lf, P);
        vector<int> one(m, -1); vector<vector<int>> ones(m); for (auto& p : P) if (p.q < 0 && T.AD[p.y][0]) { one[T.AD[p.y][0]] = p.y; ones[T.AD[p.y][0]].push_back(p.y); }
        bool c1 = true; vector<int> fw; for (int w = 1; w < m; w++) if (cnt[w] == mx) { c1 &= one[w] >= 0; fw.push_back(w); } if (!c1) continue; r.c1++;
        // choices of the f-leaf on each dot of F (all of them if several peel alone)
        bool good = false, strict = false; vector<int> ch(fw.size()); u8 lab[MX] = {0}; for (size_t i = 0; i < fw.size(); i++) lab[fw[i]] = i + 1; vector<u64> hm(m, 0); for (int w = 1; w < m; w++) if (cnt[w] && cnt[w] < mx) { lab[w] = 99; hm[w] = lhash(T.AD, 0, -1, lab); lab[w] = 0; }
        function<void(size_t)> g = [&](size_t i) { if (good && strict) return; if (i < fw.size()) { for (int y : ones[fw[i]]) { ch[i] = y; g(i + 1); } return; }
          vector<char> ok(m, 0); for (int w = 1; w < m; w++) if (one[w] >= 0) ok[w] = 1; L t; for (auto& p : P) if (p.q >= 0) { bool k = true; for (int y : ch) if (y == p.y || y == p.q) k = false; else { int y2 = y - (p.y < y) - (p.q < y); if (!cut(p.z, m - 2, 1 << y2, 1, t)) k = false; } if (k) { ok[T.AD[p.y][0]] = 1; ok[T.AD[p.q][0]] = 1; } }
          bool st = true, gd = true; for (int w = 1; w < m; w++) if (cnt[w] && !ok[w]) { st = false; bool f = false; for (int u = 1; u < m; u++) if (cnt[u] && ok[u] && hm[u] == hm[w] && cnt[w] < mx) f = true; gd &= f; } good |= gd; strict |= st; };
        g(0); r.g += good; r.s += strict; } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else { auto& r = it->second; auto& o = q.second; if (r.t.empty()) { r.t = o.t; r.mx = o.mx; } r.n += o.n; r.U += o.U; r.g += o.g; r.s += o.s; r.c1 += o.c1; } }
    map<int, array<long, 5>> h; map<int, string> e; for (auto& q : Q[0]) { auto& r = q.second; if (r.t.empty()) continue; auto& z = h[r.mx]; z[0]++; z[1] += r.U > 0; z[2] += r.c1 > 0; z[3] += r.g > 0; z[4] += r.s > 0; if (!r.g) e[r.mx] = max(e[r.mx], r.t); fprintf(F, "%d %s %d %ld %ld %ld %ld %ld\n", m, r.t.c_str(), r.mx, r.n, r.U, r.c1, r.g, r.s); }
    printf("m=%d", m); for (auto& z : h) if (z.first < 7) printf(" | t=%d trees %ld univ %ld F-alone %ld good %ld strict %ld %s", z.first, z.second[0], z.second[1], z.second[2], z.second[3], z.second[4], e[z.first].c_str()); puts(""); fflush(stdout);
    if (m < N) grow(S, m, N); if (m >= 3) S[m - 2].clear(); } }
