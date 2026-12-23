// by_gap n [step]: exact and exhaustive (every step-th labelling). For every labelling L of S on n nodes and every move of a leaf x (not v) to another node p: least number of edges h put elsewhere
// to get a labelling of T with v on 0. Grouped by u = least number of edges that do not pass over one common gap (u = 0: alpha-labelling). Also the same means weighted as the random drawing
// (longest edge first, each possible position equally likely) weights labellings: that must agree with cover_all.cpp, which shares no code with this.
#include "../jump0/core.h"
#include <omp.h>
int main(int c, char** a) { int n = atoi(a[1]); size_t st = c > 2 ? atol(a[2]) : 1; Space s; s.build(n); size_t M = s.code.size(); vector<pair<u64,u64>> by(M);
  #pragma omp parallel for
  for (size_t i = 0; i < M; i++) by[i] = {Shape(s, s.code[i]).rooted(), s.code[i]}; sort(by.begin(), by.end()); unordered_map<u64, pair<size_t,size_t>> at; for (size_t i = 0; i < M;) { size_t j = i; while (j < M && by[j].first == by[i].first) j++; at[by[i].first] = {i, j}; i = j; }
  u64 one = 0x1111111111111111ull; double H[16][16] = {}, W[16] = {}, wt = 0; long none = 0, tot = 0;
  #pragma omp parallel for schedule(dynamic, 16) reduction(+:H[:16][:16], W[:16], wt, none, tot)
  for (size_t t = 0; t < M; t += st) { u64 code = s.code[t]; P q; s.dec(code, q); int u = 99; for (int g = 1; g < n; g++) { int m = 0; for (int k = 1; k < n; k++) m += !(q.p[k] < g && q.p[k] + k >= g); u = min(u, m); }
    double pr = 1; { vector<int> co(n); iota(co.begin(), co.end(), 0); for (int k = n - 1; k; k--) { int o = 0; for (int i = 0; i + k < n; i++) o += co[i] != co[i + k]; pr /= o; int y = co[q.p[k] + k], z = co[q.p[k]]; for (int& w : co) if (w == y) w = z; } }
    Shape sh(s, code); int L = 0; for (int x = 1; x < n; x++) L += sh.deg(x) == 1; int cnt = L * (n - 2); if (!cnt) continue; wt += pr;
    for (int x = 1; x < n; x++) if (sh.deg(x) == 1) { int o = __builtin_ctz(sh.ad[x]); for (int p = 0; p < n; p++) if (p != x && p != o) { Shape T = sh; T.ad[o] ^= 1 << x; T.ad[p] |= 1 << x; T.ad[x] = 1 << p; tot++; auto it = at.find(T.rooted()); if (it == at.end()) { none++; H[u][15]++; W[15] += pr / cnt; continue; }
          int m = 99; for (size_t i = it->second.first; i < it->second.second; i++) { u64 d = by[i].second ^ code; d |= d >> 1; d |= d >> 2; m = min(m, __builtin_popcountll(d & one)); } H[u][m]++; W[m] += pr / cnt; } } }
  printf("n=%d, labellings %zu, leaf moves %ld, T has no labelling with v on 0: %ld\n", n, M / st, tot, none); for (int u = 0; u < 16; u++) { double T = 0, me = 0; int mx = 0; for (int m = 0; m < 15; m++) if (H[u][m]) T += H[u][m], me += m * H[u][m], mx = m; if (T > 0) { printf("  u=%d: moves %.0f, no labelling %.0f, least repair mean %.3f, most %d; share at least 6: %.5f\n", u, T, H[u][15], me / T, mx, accumulate(H[u] + 6, H[u] + 15, 0.0) / T); } }
  printf("  as drawn at random: share repaired with at most K edges:"); double cu = 0; for (int m = 0; m < 9; m++) { cu += W[m] / wt; printf(" %d:%.4f", m, cu); } puts(""); }
