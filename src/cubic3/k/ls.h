// Local search for a sum labelling with the ends fixed: each colour keeps a permutation of 0..N-1; a move swaps the numbers
// of two free nodes of one colour; cost = total weight of the sums no edge takes; weights grow where the search is stuck.
#pragma once
#include "../solve.h"
struct LS {
  const Tree &t; vector<int> f, cnt, w; vector<int> fr[2]; mt19937 r;
  LS(const Tree &t, unsigned seed = 1) : t(t), r(seed) {}
  // p >= 0: first spine node has number p; q >= 0: last spine node is q below the top of its colour.  1 found, -1 not found
  int run(int p, int q, long iters) {
    int n = t.n, m = n - 1; int z = q < 0 ? -1 : t.N[t.col[t.last]] - 1 - q; if (p >= 0 && p >= t.N[t.col[t.first]]) return 0; if (q >= 0 && z < 0) return 0; if (t.first == t.last && p >= 0 && q >= 0 && z != p) return 0;
    if (p >= 0 && q >= 0 && t.first != t.last && t.col[t.first] == t.col[t.last] && p == z) return 0;
    f.assign(n, -1); vector<char> used[2] = {vector<char>(t.N[0]), vector<char>(t.N[1])}; fr[0].clear(); fr[1].clear();
    auto fix = [&](int v, int x) { f[v] = x; used[t.col[v]][x] = 1; }; if (p >= 0) fix(t.first, p); if (q >= 0 && f[t.last] < 0) fix(t.last, z);
    for (int c = 0; c < 2; c++) { vector<int> x; for (int i = 0; i < t.N[c]; i++) if (!used[c][i]) x.push_back(i); shuffle(x.begin(), x.end(), r); int k = 0; for (int v = 0; v < n; v++) if (t.col[v] == c && f[v] < 0) f[v] = x[k++], fr[c].push_back(v); }
    cnt.assign(2 * n, 0); w.assign(2 * n, 1); for (int v = 1; v < n; v++) cnt[f[v] + f[t.par[v]]]++;
    int miss = 0; for (int s = 0; s < m; s++) miss += !cnt[s]; if (!miss) return 1;
    int sm[16], k = 0; auto delta = [&](int a, int b) { int d = 0; k = 0; int xa = f[a], xb = f[b];
      for (int u : t.a[a]) { if (u == b) continue; int o = f[u] + xa, nw = f[u] + xb; if (!--cnt[o]) d += w[o]; if (!cnt[nw]++) d -= w[nw]; sm[k++] = o; sm[k++] = nw; }
      for (int u : t.a[b]) { if (u == a) continue; int o = f[u] + xb, nw = f[u] + xa; if (!--cnt[o]) d += w[o]; if (!cnt[nw]++) d -= w[nw]; sm[k++] = o; sm[k++] = nw; }
      return d; };
    auto undo = [&] { for (int i = 0; i < k; i += 2) cnt[sm[i]]++, cnt[sm[i+1]]--; };
    vector<pair<int,int>> pr; for (int c = 0; c < 2; c++) for (size_t i = 0; i < fr[c].size(); i++) for (size_t j = i + 1; j < fr[c].size(); j++) pr.push_back({fr[c][i], fr[c][j]});
    if (pr.empty()) return -1; int np = pr.size(); vector<int> tabu(n, 0);
    for (long it = 1; it <= iters; it++) { int best = 1 << 30, nb = 0, bi = -1; int start = r() % np;
      for (int j = 0; j < np; j++) { int i = start + j; if (i >= np) i -= np; auto [a, b] = pr[i]; if (t.col[a] != t.col[b]) continue; int d = delta(a, b); undo(); if (tabu[a] > it && tabu[b] > it && d >= 0) continue;
        if (d < best) best = d, nb = 1, bi = i; else if (d == best && r() % ++nb == 0) bi = i; if (best < 0) break; }
      if (bi >= 0 && (best < 0 || (best == 0 && r() % 2))) { auto [a, b] = pr[bi]; delta(a, b); swap(f[a], f[b]); tabu[a] = it + 2 + r() % 4; tabu[b] = it + 2 + r() % 4; }
      else { for (int s = 0; s < m; s++) if (!cnt[s]) w[s]++; if (bi >= 0 && r() % 8 == 0) { auto [a, b] = pr[r() % np]; delta(a, b); swap(f[a], f[b]); } }
      miss = 0; for (int s = 0; s < m; s++) if (!cnt[s]) { miss++; break; } if (!miss) return 1; }
    return -1; }
};
