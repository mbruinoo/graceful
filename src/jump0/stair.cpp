// off(L) = fewest edges of the labelling L that are not on one staircase (zigzag labelling of a caterpillar); s(T) = least off over the labellings of T. stair n
#include "core.h"
#include <omp.h>
int main(int argc, char** argv) { int n = atoi(argv[1]); Space s; s.build(n); size_t M = s.code.size(); int N = n - 1, T = omp_get_max_threads(); typedef unordered_map<u64, array<u32,2>> Mp; vector<Mp> A(T), B(T); vector<array<long,16>> D(T); for (auto& d : D) d.fill(0);
  auto add = [](Mp& m, u64 k, u32 o, u32 c) { auto it = m.find(k); if (it == m.end()) m[k] = {o, c}; else if (o < it->second[0]) it->second = {o, c}; else if (o == it->second[0]) it->second[1] += c; };
  #pragma omp parallel for schedule(dynamic, 1024)
  for (size_t t = 0; t < M; t++) { int id = omp_get_thread_num(); P q; s.dec(s.code[t], q); int b[17]; for (int& x : b) x = -99; b[0] = 1; for (int k = N - 1; k >= 1; k--) { for (int i = N - k; i >= 0; i--) { int o = max(b[i], i ? b[i - 1] : -99); b[i] = o + (q.p[k] == i); } }
    int o = N - *max_element(b, b + N); D[id][o]++; Shape h(s, s.code[t]); add(A[id], h.free(), o, 1); add(B[id], h.rooted(), o, 1); }
  for (int i = 1; i < T; i++) { for (auto& x : A[i]) add(A[0], x.first, x.second[0], x.second[1]); for (auto& x : B[i]) add(B[0], x.first, x.second[0], x.second[1]); for (int j = 0; j < 16; j++) D[0][j] += D[i][j]; }
  // c(T) = n - 1 - (most edges of T in a subforest whose parts are all caterpillars), by trying edge sets of growing size
  map<u64,u64> rep; for (u64 c : s.code) { if (rep.size() == A[0].size()) break; rep.emplace(Shape(s, c).free(), c); }
  auto cat = [&](const int* ad) { for (int x = 0; x < n; x++) { int k = 0, a = ad[x]; while (a) { int y = __builtin_ctz(a); a &= a - 1; k += __builtin_popcount(ad[y]) > 1; } if (k > 2) return false; } return true; };
  map<array<int,2>, array<long,3>> J; for (auto& r : rep) { P q; s.dec(r.second, q); int c = -1; for (int m = 0; c < 0; m++) for (int w = 0; w < 1 << N; w++) if (__builtin_popcount(w) == m) { int ad[16] = {0}; for (int k = 1; k <= N; k++) if (!(w >> (k - 1) & 1)) { ad[q.p[k]] |= 1 << (q.p[k] + k); ad[q.p[k] + k] |= 1 << q.p[k]; } if (cat(ad)) { c = m; break; } }
    auto x = A[0][r.first]; auto& j = J[{c, (int)x[0]}]; if (!j[0]) j[1] = x[1]; j[0]++; j[1] = min<long>(j[1], x[1]); j[2] += x[1]; if ((int)x[0] > c) { Shape h(s, r.second); int ev = 0; for (int z = 0; z < n; z++) ev += h.deg(z) % 2 == 0; printf("  extra: needed %d, off %u, nodes of even degree %d: %s\n", c, x[0], ev, arcs(s, r.second).c_str()); } }
  printf("n=%d labellings by off:", n); for (int j = 0; j < 16; j++) if (D[0][j]) printf(" %d:%ld", j, D[0][j]); puts("");
  for (auto& j : J) printf("  exchanges needed %d, least off %d: %ld trees, labellings at the least: min %ld mean %.1f\n", j.first[0], j.first[1], j.second[0], j.second[1], double(j.second[2]) / j.second[0]);
  map<int,int> K; for (auto& x : B[0]) K[x.second[0]]++; printf("  (T, v) with v on 0, by least off:"); for (auto& k : K) printf(" %d:%d", k.first, k.second); puts(""); }
