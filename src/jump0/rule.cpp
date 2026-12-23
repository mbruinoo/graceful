// Moves by rule (after Cattell 2007): start from the zigzag labellings of all caterpillars, list every same-length move, repeat. rule n depth [show]
#include "core.h"
int main(int argc, char** argv) { int n = atoi(argv[1]), D = atoi(argv[2]), show = argc > 3 ? atoi(argv[3]) : 0; Space s; s.build(n); size_t M = s.code.size();
  vector<int8_t> d(M, -1); vector<int> fr; unordered_map<u64,int> F, R; unordered_set<u64> all, allr; map<u64,u64> rep;
  // a caterpillar's zigzag labelling: edge lengths N..1, each edge moves one end by one step: left end +0 (right end -1) or left end +1
  for (int w = 0; w < 1 << (n - 2); w++) { P q; int x = 0; q.p[n - 1] = 0; for (int k = n - 2; k >= 1; k--) { x += w >> (k - 1) & 1; q.p[k] = x; } int i = s.find(s.enc(q)); assert(i >= 0); if (d[i] < 0) d[i] = 0, fr.push_back(i); }
  vector<u64> fs(M), rs(M); 
  #pragma omp parallel for schedule(dynamic, 1024)
  for (size_t t = 0; t < M; t++) { Shape h(s, s.code[t]); fs[t] = h.free(); rs[t] = h.rooted(); }
  for (size_t t = 0; t < M; t++) { all.insert(fs[t]); allr.insert(rs[t]); rep[fs[t]] = s.code[t]; }
  printf("n=%d zigzag labellings %zu of %zu; trees %zu, rooted %zu |", n, fr.size(), M, all.size(), allr.size());
  for (int k = 0; k <= D; k++) { for (int i : fr) F.emplace(fs[i], k), R.emplace(rs[i], k); printf(" after %d: trees %zu rooted %zu;", k, F.size(), R.size()); vector<int> nx; if (k < D) for (int i : fr) s.jumps(s.code[i], [&](int, int, u64 c) { int j = s.find(c); if (d[j] < 0) d[j] = k + 1, nx.push_back(j); }); fr = nx; }
  puts("");
  // c(T): least number of edges to exchange (any lengths) to turn T into a caterpillar = distance in the graph of trees
  map<u64,int> c; vector<u64> L; for (auto& x : F) if (x.second == 0) c[x.first] = 0, L.push_back(x.first);
  for (int k = 1; L.size(); k++) { vector<u64> nx; for (u64 f : L) { Shape h(s, rep[f]); for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (h.ad[a] >> b & 1) { h.ad[a] ^= 1 << b; h.ad[b] ^= 1 << a; int S = 1 << a, fr = S; while (fr) { int w = 0; while (fr) { int x = __builtin_ctz(fr); fr &= fr - 1; w |= h.ad[x]; } fr = w & ~S; S |= fr; }
        for (int x = 0; x < n; x++) if (S >> x & 1) for (int y = 0; y < n; y++) if (!(S >> y & 1)) { h.ad[x] ^= 1 << y; h.ad[y] ^= 1 << x; u64 g = h.free(); if (!c.count(g)) c[g] = k, nx.push_back(g); h.ad[x] ^= 1 << y; h.ad[y] ^= 1 << x; } h.ad[a] ^= 1 << b; h.ad[b] ^= 1 << a; } } L = nx; }
  map<pair<int,int>,int> J; for (u64 f : all) { int d = F.count(f) ? F[f] : 99; J[{c[f], d}]++; if (d > c[f] && show) printf("  needs %d, takes %d: %s\n", c[f], d, arcs(s, rep[f]).c_str()); }
  for (auto& x : J) printf("  exchanges needed %d, moves from a zigzag labelling %d: %d trees\n", x.first.first, x.first.second, x.second); }
