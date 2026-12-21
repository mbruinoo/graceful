// hered.cpp: chains of whole layers.  Hc: L universal and L minus one leaf of every leaf-bearing dot (not v) is Hc, down to the star.  Hd: the same with all leaves of T other than the spares.   usage: ./hered N [OUT]
#include "bl.h"
struct R { string t; int f = 0; long n[3] = {0, 0, 0}; };
int main(int argc, char** a) { int N = atoi(a[1]); FILE* F = argc > 2 ? fopen(a[2], "w") : nullptr; vector<SSet> S(N + 1); seed(S);
  for (int m = 2; m <= N; m++) { vector<unordered_map<u64, R>> Q(NT);
    if (m >= 3) par([&](int s, int th) { Tr T; vector<int> lf; vector<Pred> P; vector<u8> fl; for (auto& it : S[m].h[s]) { const L& x = it.first; adj(x, m, T.AD); u64 h = T.dfsh(0, -1); leaves(T.AD, m, lf); int j = 0; for (int y : lf) j += T.AD[y][0] == 0; if (j < 2) continue; preds(x, m, lf, S, P, fl); auto& r = Q[th][h]; if (r.t.empty()) r.t = T.mstr(0, -1, -1); if (!isU(T, lf, P)) continue;
        int f = 1, all = 0; vector<vector<int>> G(m); vector<int> ws; for (int y : lf) if (T.AD[y][0]) { all |= 1 << y; if (G[T.AD[y][0]].empty()) ws.push_back(T.AD[y][0]); G[T.AD[y][0]].push_back(y); }
        if (!all) f = 7; else { L z; int k = __builtin_popcount(all); if (cut(x, m, all, k, z)) if (auto p = S[m - k].find(z)) f |= *p & 4;
          k = ws.size(); function<void(size_t, int)> g = [&](size_t i, int mk) { if (f & 2) return; if (i == ws.size()) { if (cut(x, m, mk, k, z)) if (auto p = S[m - k].find(z)) f |= *p & 2; return; } for (int y : G[ws[i]]) g(i + 1, mk | 1 << y); }; g(0, 0); }
        it.second = 8 | f; r.f |= f; r.n[0]++; r.n[1] += f >> 1 & 1; r.n[2] += f >> 2 & 1; } });
    for (int i = 1; i < NT; i++) for (auto& q : Q[i]) { auto& r = Q[0][q.first]; if (r.t.empty()) r.t = q.second.t; r.f |= q.second.f; for (int k = 0; k < 3; k++) r.n[k] += q.second.n[k]; }
    long c[5] = {0}; for (auto& q : Q[0]) { auto& r = q.second; c[0]++; c[1] += r.f & 1; c[2] += r.f >> 1 & 1; c[3] += r.f >> 2 & 1; c[4] += (r.f & 6) != 0; if (F) fprintf(F, "%d %s %d %ld %ld %ld\n", m, r.t.c_str(), r.f, r.n[0], r.n[1], r.n[2]); } printf("m=%d trees %ld universal %ld Hc %ld Hd %ld either %ld\n", m, c[0], c[1], c[2], c[3], c[4]); fflush(stdout); if (F) fflush(F);
    if (m < N) grow(S, m, N); } }
