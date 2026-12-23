// census n [cap] [minv]: labellings, rooted trees, jumps per labelling, components, diameter of the largest component.
#include "core.h"
int main(int c, char** a) {
  Space s; int n = atoi(a[1]); s.build(n, c > 2 ? atoi(a[2]) : 99, c > 3 ? atoi(a[3]) : 1); int M = s.code.size();
  vector<u32> off(M + 1), to; size_t loose = 0, mn = 1e9, mx = 0;
  for (int i = 0; i < M; i++) { off[i] = to.size(); s.jumps(s.code[i], [&](int, int, u64 d) { int j = s.find(d); if (j >= 0) to.push_back(j); }); size_t k = to.size() - off[i]; loose += !k; mn = min(mn, k); mx = max(mx, k); } off[M] = to.size();
  vector<int> comp(M, -1); vector<int> sz; vector<u32> q; for (int i = 0; i < M; i++) if (comp[i] < 0) { q = {(u32)i}; comp[i] = sz.size(); for (size_t h = 0; h < q.size(); h++) for (u32 e = off[q[h]]; e < off[q[h] + 1]; e++) if (comp[to[e]] < 0) { comp[to[e]] = sz.size(); q.push_back(to[e]); } sz.push_back(q.size()); }
  int big = max_element(sz.begin(), sz.end()) - sz.begin();
  unordered_set<u64> R, F, Rb; for (int i = 0; i < M; i++) { Shape t(s, s.code[i]); u64 r = t.rooted(); if (R.insert(r).second) F.insert(t.free()); if (comp[i] == big) Rb.insert(r); }
  // diameter: exact = max ecc by iFUB from a central-ish start, all in the largest component
  vector<int> d(M); auto bfs = [&](u32 r) { fill(d.begin(), d.end(), -1); d[r] = 0; q = {r}; for (size_t h = 0; h < q.size(); h++) for (u32 e = off[q[h]]; e < off[q[h] + 1]; e++) if (d[to[e]] < 0) { d[to[e]] = d[q[h]] + 1; q.push_back(to[e]); } return (int)d[q.back()]; };
  u32 st = 0; while (comp[st] != big) st++; int lb = 0; u32 mid = st, x = st; for (int it = 0; it < 6; it++) { bfs(x); u32 y = q.back(); lb = max(lb, bfs(y)); u32 z = q.back(); vector<int> dy = d; int e = bfs(z); for (int i = 0; i < M; i++) if (d[i] == e / 2 && dy[i] == e - e / 2) { mid = i; break; } x = mid; }
  // star as the centre if smaller eccentricity
  int e0 = bfs(mid); int si = s.find(0); int es = si >= 0 ? bfs(si) : 999; u32 ctr = es < e0 ? si : mid; int e = bfs(ctr); vector<u32> ord = q; vector<int> lev = d; int ub = 2 * e; bool exact = false; double T = clock(); size_t done = 0; 
  for (int h = (int)ord.size() - 1; h >= 0; h--) { int L = lev[ord[h]]; ub = max(lb, 2 * L); if (lb >= 2 * L) { ub = lb; exact = true; break; } lb = max(lb, bfs(ord[h])); done++; if ((clock() - T) / CLOCKS_PER_SEC > (c > 4 ? atof(a[4]) : 50)) break; if (!h) { exact = true; ub = lb; } }
  map<int,int> h; for (int z : sz) h[z]++;
  printf("n %d cap %d minv %d | labellings %d rooted %zu trees %zu | jumps mean %.2f min %zu max %zu, none %zu | components %zu largest %d (%.4f%%), rooted trees in it %zu | ecc(star) %d | diameter %d%s\n", n, s.cap, s.minv, M, R.size(), F.size(), to.size() / (double)M, mn, mx, loose, sz.size(), sz[big], 100. * sz[big] / M, Rb.size(), es, lb, exact ? "" : (" .. " + to_string(ub)).c_str());
  if (sz.size() > 1) { printf("   sizes:"); int k = 0; for (auto it = h.rbegin(); it != h.rend() && k < 10; ++it, k++) printf(" %dx%d", it->first, it->second); puts(""); }
}
