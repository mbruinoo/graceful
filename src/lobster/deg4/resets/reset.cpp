// Which stretches are resets?   ./reset L OUT rows...   For every word of 1..L letters, exits from entry places 0..5 (composed blocks).
// OUT: binary, for each length 1..L, all words in order of base-15 value (first letter most significant), 6 uint32 masks each.
#include "table.h"
#include <thread>
#include <atomic>
int main(int c, char **v) { int L = atoi(v[1]); long nr = load(vector<string>(v + 3, v + c)); fprintf(stderr, "%ld rows, %zu trie nodes, places to %d\n", nr, T.size(), P - 1);
  vector<vector<uint32_t>> R(L + 1); long n = 1; for (int d = 1; d <= L; d++) { n *= 15; R[d].assign(n * 6, 0); }
  vector<thread> th; atomic<int> it{0};
  for (int t = 0; t < 4; t++) th.emplace_back([&] { int i; while ((i = it++) < 225) { int first = i / 15, second = i % 15;
      function<void(array<S,6>&, int, long)> go = [&](array<S,6> &s, int d, long code) {
        for (int l = 0; l < 15; l++) { if (d == 0 && l != first) continue; if (d == 1 && l != second) continue;
          array<S,6> o; long k = code * 15 + l; bool any = false;
          for (int p = 0; p < 6; p++) { if (s[p].empty()) continue; uint32_t m = step(s[p], l, o[p]); if (d > 0 || second == 0) R[d + 1][k * 6 + p] = m; any |= !o[p].empty(); }
          if (d + 1 < L && any) go(o, d + 1, k); } };
      array<S,6> s; for (int p = 0; p < 6; p++) s[p] = {root[p]}; go(s, 0, 0); } });
  for (auto &x : th) x.join();
  FILE *f = fopen(v[2], "w"); for (int d = 1; d <= L; d++) fwrite(R[d].data(), 4, R[d].size(), f); fclose(f);
  static const int WIN[][6] = {{0,1,2,3,4,5},{0,1,2,-1},{0,3,-1},{1,2,3,4,-1},{0,1,-1},{0,-1},{1,-1},{0,2,-1}};
  for (auto &W : WIN) { int mask = 0; vector<int> ps; for (int k = 0; k < 6 && W[k] >= 0; k++) ps.push_back(W[k]), mask |= 1 << W[k];
    printf("window {"); for (int p : ps) printf("%d", p); printf("}:");
    long m = 1; for (int d = 1; d <= L; d++) { m *= 15; long res = 0; double pairs = 0; for (long k = 0; k < m; k++) { bool all = true; for (int p : ps) { int h = __builtin_popcount(R[d][k*6+p] & mask); pairs += h; all &= h == (int)ps.size(); } res += all; }
      printf("  L%d resets %ld (%.2f%%) pairs %.1f%%", d, res, 100.0 * res / m, 100 * pairs / m / ps.size() / ps.size()); }
    puts(""); } }
