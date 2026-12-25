// ends M N [LIM] [SAMPLE]: words of N nodes, any bare runs: which places q can the last step take when the first step is on p = 0 or 1 (alpha)?
// Exact tables (complete enumeration) for all words of at most M nodes; one or two cuts (joining rule); complete search for the rest.
// Word: letters 0/1 along a longest path, first and last letter 0 (they are leaves). Here ALL words, any end letters.
// Every missed pair is classed: P = parity rule, S = exact sum of all edge sums impossible, Z = below the forced zigzag of a bare beginning, C = corner q < 4 after that, X = unexplained.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef vector<int> V; typedef unsigned long long U;
struct G { int n, L, f[2]; vector<V> ad; V cls;
  G(const string& w) { L = w.size(); ad.assign(L, {}); for (int i = 0; i < L; i++) cls.push_back(i & 1); for (int i = 0; i + 1 < L; i++) ad[i].push_back(i + 1), ad[i + 1].push_back(i);
    for (int i = 0; i < L; i++) if (w[i] == '1') { int k = ad.size(); ad.push_back({i}); ad[i].push_back(k); cls.push_back(!(i & 1)); } n = ad.size(); f[0] = count(cls.begin(), cls.end(), 0); f[1] = n - f[0]; } };
struct S { const G& g; V pos, un; V row[2]; vector<char> used; long lim = -1, nodes = 0; bool cut = false, all = false; mt19937 r; function<void(const V&)> hit;
  S(const G& g) : g(g) { reset(); } void reset() { pos.assign(g.n, -1); row[0].assign(g.f[0], -1); row[1].assign(g.f[1], -1); used.assign(2 * g.n + 2, 0); un.resize(g.n); for (int i = 0; i < g.n; i++) un[i] = g.ad[i].size(); nodes = 0; cut = false; }
  bool put(int u, int p) { int T[4], k = 0; for (int x : g.ad[u]) if (pos[x] >= 0) { int q = pos[x] + p; if (used[q]) return false; T[k++] = q; } pos[u] = p; row[g.cls[u]][p] = u; for (int i = 0; i < k; i++) used[T[i]] = 1; for (int x : g.ad[u]) un[x]--; return true; }
  void rem(int u) { int p = pos[u]; pos[u] = -1; row[g.cls[u]][p] = -1; for (int x : g.ad[u]) { un[x]++; if (pos[x] >= 0) used[pos[x] + p] = 0; } }
  bool rec(int s) { if (lim >= 0 && ++nodes > lim) { cut = true; return false; } while (s < g.n - 1 && used[s]) s++; if (s == g.n - 1) { if (all) { hit(pos); return false; } return true; }
    struct C { int u, p, z, q, k; }; vector<C> c; for (int i = max(0, s - g.f[1] + 1); i <= min(s, g.f[0] - 1); i++) { int j = s - i, x = row[0][i], y = row[1][j]; if (x >= 0 && y >= 0) continue;
      if (x >= 0 || y >= 0) { int a = x >= 0 ? x : y, p = x >= 0 ? j : i; if (un[a]) for (int u : g.ad[a]) if (pos[u] < 0) c.push_back({u, p, -1, 0, (int)(r() % 64)}); }
      else for (int u = 0; u < g.n; u++) if (!g.cls[u] && pos[u] < 0) for (int z : g.ad[u]) if (pos[z] < 0) c.push_back({u, i, z, j, (int)(r() % 64) + 40}); }
    if (!all) sort(c.begin(), c.end(), [](const C& a, const C& b) { return a.k < b.k; });
    for (auto& e : c) { if (!put(e.u, e.p)) continue; if (e.z < 0) { if (rec(s + 1)) return true; } else if (put(e.z, e.q)) { if (rec(s + 1)) return true; rem(e.z); } rem(e.u); if (cut) return false; } return false; } };
struct T { int L, n, f[2]; vector<vector<U>> t; U dl; }; // t[v][a]: places of v with first step on a; dl: depths of the last step
unordered_map<string, T> tab;
void words(int m, vector<string>& o, string s = "") { if (m == 0) { o.push_back(s); return; } words(m - 1, o, s + "0"); if (m > 1) words(m - 2, o, s + "1"); }

int main(int c, char** a) { int M = atoi(a[1]), n = atoi(a[2]); long LIM = c > 3 ? atol(a[3]) : 200000; long SM = c > 4 ? atol(a[4]) : 0;
  vector<string> W; for (int m = 1; m <= M; m++) words(m, W); vector<T> R(W.size());
#pragma omp parallel for schedule(dynamic)
  for (long i = (long)W.size() - 1; i >= 0; i--) { G g(W[i]); T& t = R[i]; t.L = g.L; t.n = g.n; t.f[0] = g.f[0]; t.f[1] = g.f[1]; t.t.assign(1, vector<U>(g.f[0], 0)); t.dl = 0; if (g.n == 1) { t.t[0][0] = 1; continue; }
    S s(g); s.all = true; s.hit = [&](const V& p) { t.t[0][p[0]] |= 1ull << p[g.L - 1]; }; s.rec(0); }
  for (size_t i = 0; i < W.size(); i++) tab[W[i]] = move(R[i]);
  vector<string> B; words(n, B); if (SM && SM < (long)B.size()) { mt19937 r(5); shuffle(B.begin(), B.end(), r); B.resize(SM); } map<string, long> cnt; long pairs = 0, op = 0;
#pragma omp parallel for schedule(dynamic, 4) reduction(+:pairs, op)
  for (size_t i = 0; i < B.size(); i++) { const string& w = B[i]; G g(w); int lc = (g.L - 1) & 1, Q = g.f[lc]; U got[2] = {0, 0};
    for (int cu = 1; cu < g.L; cu++) { auto x = tab.find(w.substr(0, cu)); if (x == tab.end()) continue; auto y = tab.find(w.substr(cu)); if (y == tab.end()) continue; const T &X = x->second, &Y = y->second; int zs = (cu - 1) & 1, us = cu & 1, Px = X.f[zs]; int yl = (Y.L - 1) & 1; (void)yl; (void)us;
      for (int p = 0; p < 2; p++) { // x low: z depth d, u place d; first on p, last on X.f[lc] + b
        if (p < X.f[0]) for (int d = 0; d < min(Px, Y.f[0]); d++) if (X.t[0][p] >> (Px - 1 - d) & 1) got[p] |= Y.t[0][d] << X.f[lc];
        // y low: u depth d, z place d; first on Y.f[side 0] + a
        int ys = Y.f[cu & 1]; if (p - ys >= 0 && p - ys < X.f[0]) for (int d = 0; d < min(Px, Y.f[0]); d++) if (X.t[0][p - ys] >> d & 1) got[p] |= Y.t[0][Y.f[0] - 1 - d]; } }
    int bare = 0; while (bare < g.L && w[bare] == '0') bare++; int ones = g.n - g.L;
    for (int p = 0; p < 2 && p < g.f[0]; p++) for (int q = 0; q < Q; q++) { if (lc == 0 && p == q) continue; pairs++; if (got[p] >> q & 1) continue;
      V fix(g.n, -1); fix[0] = p; fix[g.L - 1] = q; long lo = 0, hi = 0; for (int s = 0; s < 2; s++) { V pl, dg; for (int v = 0; v < g.n; v++) if (g.cls[v] == s) { if (fix[v] >= 0) { lo += (long)fix[v] * g.ad[v].size(); hi += (long)fix[v] * g.ad[v].size(); } else dg.push_back(g.ad[v].size()); } for (int t = 0; t < g.f[s]; t++) if (!((s == 0 && t == p) || (s == lc && t == q))) pl.push_back(t); sort(dg.begin(), dg.end()); int k = pl.size(); for (int t = 0; t < k; t++) hi += pl[t] * dg[t], lo += pl[t] * dg[k - 1 - t]; }
      long C = (long)(g.n - 1) * (g.n - 2) / 2; const char* why = 0; bool two = false; for (int v = 0; v < g.n; v++) if (fix[v] < 0 && g.ad[v].size() == 2) two = true;
      S s(g); int res = -1; for (int tr = 0; tr < 40 && res < 0; tr++) { s.reset(); s.r.seed(tr * 77 + 1); s.lim = tr < 30 ? LIM / 50 + 500 : LIM * (tr - 29); if (!s.put(0, p) || !s.put(g.L - 1, q)) { res = 0; break; } if (s.rec(0)) res = 1; else if (!s.cut) res = 0; }
      if (res == 1) continue; if (res < 0) op++;
      int off = p == 0 && w[0] == '0' ? (bare + (lc ? 0 : 1)) / 2 : 0; if (C < lo || C > hi) why = "S"; else if (!two && ((C - lo) & 1)) why = "P"; else if (q < off) why = "Z"; else if (q < off + 4) why = "C"; else why = "X"; if (res < 0) why = "O";
#pragma omp critical
      { char b[80]; int run = 0, r = 0; for (char ch : w) { r = ch == '0' ? r + 1 : 0; run = max(run, r); } snprintf(b, 80, "%s ones %d%s", why, min(ones, 6), run < 3 ? " no000" : ""); cnt[b]++; if (why[0] == 'X' || why[0] == 'O') printf("%s %s p %d q %d of %d ones %d\n", why, w.c_str(), p, q, Q, ones); } } }
  printf("n %d words %zu pairs %ld open %ld\n", n, B.size(), pairs, op); for (auto& k : cnt) printf("  %s: %ld\n", k.first.c_str(), k.second); }
