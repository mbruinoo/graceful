// climb.cpp: do universal lines grow out of universal lines?  v on slot 0, class A, all trees at once.   usage: ./climb MAXN
#include "shard.h"
static const char* FN[] = {"U: universal line", "E1: some U from a U", "CO: chain of U-lines", "Ey: every y adds U to U", "A1: a leaf y all of U(T-y) take"}; static const int NF = 5;
struct R { int f = 0, j = 0; string t; long nU = 0, n = 0; set<u64> need, have; int A1 = 0; double best = 0; };
int main(int argc, char** argv) { int N = atoi(argv[1]); vector<SSet> S(N + 1); L e; memset(e.a, 0, MX); S[2].h[SSet::sh(e)][e] = 8 | 1 | 2;   // bit0 U, bit1 CO, bit3 buildable
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); u64 rt = T.dfsh(0, -1); vector<int> lf; int sp = 0; for (int y = 1; y < m; y++) if (T.AD[y].size() == 1) { lf.push_back(y); sp += T.AD[y][0] == 0; }
        u8 g[MX] = {0}; bool preU = false, preC = false; u8 gu[MX] = {0}; L z, t; for (int y : lf) if (cut(x, m, 1 << y, 1, z)) if (auto p = S[m - 1].find(z)) { g[y] |= 1; gu[y] |= *p & 1; preU |= *p & 1; preC |= *p >> 1 & 1; }
        for (size_t a = 0; a < lf.size(); a++) for (size_t b = a + 1; b < lf.size(); b++) { int y = lf[a], q = lf[b]; if (!cut(x, m, 1 << y | 1 << q, 2, z)) continue; auto p = S[m - 2].find(z); if (!p || cut(x, m, 1 << y, 1, t) || cut(x, m, 1 << q, 1, t)) continue; g[y] = g[q] = 1; if (*p & 1) { gu[y] |= 1; gu[q] |= 1; preU = true; } preC |= *p >> 1 & 1; }
        set<u64> A, O, Y; for (int y : lf) if (T.AD[y][0]) { u64 h = T.marked(y); A.insert(h); if (g[y]) O.insert(h); if (gu[y]) Y.insert(h); }
        bool U = A.size() == O.size(), C = U && (preC || A.empty()); it.second = 8 | U | C << 1; auto& r = Q[th][rt]; if (r.t.empty()) { r.t = T.mstr(0, -1, -1); r.j = sp; r.need = A; } r.n++; if (U) { r.nU++; r.f |= 1; if (preU || A.empty()) r.f |= 2; if (C) r.f |= 4; r.have.insert(Y.begin(), Y.end()); } } });
    auto merge = [&](auto& Q, auto f) { for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto it = Q[0].find(q.first); if (it == Q[0].end()) Q[0].insert(q); else f(it->second, q.second); } };
    merge(Q, [](R& a, R& b) { a.f |= b.f; a.n += b.n; a.nU += b.nU; a.have.insert(b.have.begin(), b.have.end()); });
    // A1: for every U-line of m-1 dots and every single insert of a non-spare leaf: does some insert of that kind give a U-line?
    struct P { u64 T = 0; long tot = 0, ok = 0; }; vector<unordered_map<u64, P>> W(NT);
    if (m >= 4) par([&](int s, int th) { Tr T; for (auto& it : S[m - 1].h[s]) if (it.second & 1) { map<u64, pair<u64, bool>> got; // one entry for every dot w: hash of T + y on w
          Tr T0; adj(it.first, m - 1, T0.AD); for (int w = 1; w < m - 1; w++) { T.AD = T0.AD; T.AD.push_back({w}); T.AD[w].push_back(m - 1); u64 r = T.dfsh(0, -1); got.insert({T.marked(m - 1), {r, false}}); }
          moves(it.first, m - 1, [&](const L& y, int, int sz, int s0, int) { if (sz != 1 || s0 == 0) return; auto p = S[m].find(y); if (!p || !(*p & 1)) return; adj(y, m, T.AD); T.dfsh(0, -1); auto g = got.find(T.marked(s0)); if (g != got.end()) g->second.second = true; });
          for (auto& g : got) { auto& p = W[th][g.first]; p.T = g.second.first; p.tot++; p.ok += g.second.second; } } });
    merge(W, [](P& a, P& b) { a.tot += b.tot; a.ok += b.ok; });
    for (auto& w : W[0]) { auto q = Q[0].find(w.second.T); if (q == Q[0].end()) continue; if (w.second.ok == w.second.tot) q->second.f |= 16; q->second.best = max(q->second.best, double(w.second.ok) / w.second.tot); }
    if (m >= 5) { array<long, 7> tj{}, mn; mn.fill(1L << 40); for (auto& q : Q[0]) { auto& r = q.second; int j = min(6, r.j); tj[j]++; mn[j] = min(mn[j], r.nU); if (r.need == r.have || r.need.empty()) r.f |= 8; if (r.need.empty()) r.f |= 31; }
      printf("m=%d rooted trees by spares 0..6:", m); for (long t : tj) printf(" %ld", t); printf("  fewest U-lines:"); for (long t : mn) if (t < 1L << 40) printf(" %ld", t); else printf(" -"); double av = 0; long c = 0; for (auto& q : Q[0]) if (q.second.j >= 2 && !q.second.need.empty()) { av += q.second.best; c++; } printf("  best share of U(T-y) that extends, mean j>=2: %.3f\n", c ? av / c : 0.);
      for (int i = 0; i < NF; i++) { array<long, 7> b{}; string ex[7]; for (auto& q : Q[0]) if (!(q.second.f >> i & 1)) { int j = min(6, q.second.j); b[j]++; if (ex[j].empty() || q.second.t < ex[j]) ex[j] = q.second.t; } printf("   %-32s missing:", FN[i]); for (long t : b) printf(" %ld", t); for (int j = 1; j < 5; j++) if (b[j]) printf("  j%d %s", j, ex[j].c_str()); printf("\n"); } fflush(stdout); }
    if (m >= 3) S[m - 2].clear(); if (m < N) grow(S, m, N); } }
