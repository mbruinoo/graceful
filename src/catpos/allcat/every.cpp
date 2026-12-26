// every M LO HI [LIM]: all caterpillars with at most 3 edges per node (any bare runs), LO..HI nodes, every node on every place (alpha).
// Exact tables (complete enumeration) for all words of at most M nodes; one or two cuts (joining rule); complete search for the rest.
// Word: letters 0/1 along a longest path, first and last letter 0 (they are leaves). Prints every miss.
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
int main(int c, char** a) { int M = atoi(a[1]), lo = atoi(a[2]), hi = atoi(a[3]); long LIM = c > 4 ? atol(a[4]) : 200000;
  vector<string> W; for (int m = 1; m <= M; m++) words(m, W); vector<T> R(W.size());
#pragma omp parallel for schedule(dynamic)
  for (long i = (long)W.size() - 1; i >= 0; i--) { G g(W[i]); T& t = R[i]; t.L = g.L; t.n = g.n; t.f[0] = g.f[0]; t.f[1] = g.f[1]; t.t.assign(g.n, vector<U>(g.f[0], 0)); t.dl = 0; if (g.n == 1) { t.t[0][0] = 1; t.dl = 1; continue; }
    S s(g); s.all = true; int Q = g.f[(g.L - 1) & 1]; s.hit = [&](const V& p) { for (int v = 0; v < g.n; v++) t.t[v][p[0]] |= 1ull << p[v]; t.dl |= 1ull << (Q - 1 - p[g.L - 1]); }; s.rec(0); }
  for (size_t i = 0; i < W.size(); i++) tab[W[i]] = move(R[i]); fprintf(stderr, "tables: %zu words\n", tab.size());
  for (int n = lo; n <= hi; n++) { vector<string> A, B; words(n - 2, A); for (auto& s : A) { string q(s.rbegin(), s.rend()); if (s <= q) B.push_back("0" + s + "0"); } vector<string>().swap(A); long pairs = 0, sr = 0, imp = 0, op = 0, exc = 0;
#pragma omp parallel for schedule(dynamic, 16) reduction(+:pairs, sr, imp, op, exc)
    for (size_t i = 0; i < B.size(); i++) { const string& w = B[i]; G g(w); vector<U> got(g.n, 0); string rw(w.rbegin(), w.rend());
      for (int dir = 0; dir < 2; dir++) { const string& z = dir ? rw : w; G h(z); V mp(h.n); /* node of z -> node of w */ { int lf = 0; V lw(g.L, -1); for (int k = g.L; k < g.n; k++) lw[g.ad[k][0]] = k; for (int k = 0; k < h.L; k++) mp[k] = dir ? g.L - 1 - k : k; for (int k = h.L; k < h.n; k++) mp[k] = dir ? lw[g.L - 1 - h.ad[k][0]] : k; (void)lf; }
        for (int cu = 1; cu < h.L; cu++) { auto x = tab.find(z.substr(0, cu)); if (x == tab.end()) continue; auto y = tab.find(z.substr(cu)); if (y == tab.end()) continue; const T &X = x->second, &Y = y->second;
          int k1 = 0; for (int k = 0; k < cu; k++) k1 += z[k] == '1';
          for (int v = 0; v < Y.n; v++) { U m = 0; for (int d = 0; d < Y.f[0]; d++) if (X.dl >> d & 1) m |= Y.t[v][d]; if (!m) continue; int vz = v < Y.L ? v + cu : h.L + k1 + (v - Y.L); int cl = h.cls[vz]; /* x has X.f[cl] nodes on this side */ got[mp[vz]] |= m << X.f[cl]; /* inside out */ U r = 0; int F = h.f[cl]; U mm = m << X.f[cl]; for (int p = 0; p < F; p++) if (mm >> p & 1) r |= 1ull << (F - 1 - p); got[mp[vz]] |= r; } } }
      for (int v = 0; v < g.n; v++) { int F = g.f[g.cls[v]]; pairs += F; for (int t = 0; 2 * t < F; t++) if (!(got[v] >> t & 1)) {
          { int two = 0; for (auto& q : g.ad) two += q.size() == 2; if (two == 1 && g.ad[v].size() == 2 && (t & 1)) { exc++; continue; } if (two == g.n - 2 && n % 4 == 1 && g.ad[v].size() == 1 && t == (n - 1) / 4) { exc++; continue; } } // the two known exceptions, impossible by a count
          S s(g); sr++; int res = -1; for (int tr = 0; tr < 40 && res < 0; tr++) { s.reset(); s.r.seed(tr * 77 + 1); s.lim = tr < 30 ? LIM / 50 + 500 : LIM * (tr - 29); s.put(v, t); if (s.rec(0)) res = 1; else if (!s.cut) res = 0; }
          if (res == 1) continue; if (res == 0) imp++; else op++;
#pragma omp critical
          { printf("%d %s node %d (step %d%s) place %d of %d %s\n", n, w.c_str(), v, v < g.L ? v : g.ad[v][0], v < g.L ? "" : " leaf", t, F, res ? "OPEN" : "impossible"); fflush(stdout); } } } }
    printf("n %d: trees %zu pairs %ld searched %ld impossible %ld open %ld known exceptions (half the places) %ld\n", n, B.size(), pairs, sr, imp, op, exc); fflush(stdout); } }
