// long BLOCK SEED [MISSES] < words   or   ALL=n long BLOCK SEED MISSES (every tree with n nodes, n1-n2 allowed); SEARCH=limit: complete search for what joining does not give
// long words with any bare runs. Which places does every node take, using only joinings of pieces?
// Pairs (first, last) of every stretch by joining, seeds complete to BLOCK nodes; v in a short stretch B with exact triples; then prefix (or suffix), then pieces on the other side.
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

typedef unsigned __int128 B1; const int K = 128; B1 one(int k) { return (B1)1 << k; }
struct R { int fa, fb, sz[2]; vector<B1> m; }; // pairs: m[place of first] = places of last; sz by absolute side
struct Tr { set<array<int, 3>> t; };
void words(int m, vector<string>& o, string s = "") { if (m == 0) { o.push_back(s); return; } words(m - 1, o, s + "0"); if (m > 1) words(m - 2, o, s + "1"); }
int main(int c, char** a) { int BL = atoi(a[1]), SD = atoi(a[2]); int show = c > 3 ? atoi(a[3]) : 20; vector<string> W; string l; if (getenv("ALL")) { int n1 = 0, n2 = 0; int k = sscanf(getenv("ALL"), "%d-%d", &n1, &n2); if (k < 2) n2 = n1; for (int n = n1; n <= n2; n++) { vector<string> A; words(n - 2, A); for (auto& s : A) { string q(s.rbegin(), s.rend()); if (s <= q) W.push_back("0" + s + "0"); } } } else while (cin >> l) W.push_back(l);
  long SL = getenv("SEARCH") ? atol(getenv("SEARCH")) : 0; long found = 0, imp = 0, exc = 0;
  auto trip0 = [](const string& s) { G h(s); vector<set<array<int, 3>>> o(h.n); if (h.n == 1) o[0].insert({0, 0, 0}); else { S q(h); q.all = true; q.hit = [&](const V& p) { for (int v = 0; v < h.n; v++) o[v].insert({p[0], p[v], p[h.L - 1]}); }; q.rec(0); } vector<vector<array<int, 3>>> r; for (auto& x : o) r.emplace_back(x.begin(), x.end()); return r; };
  unordered_map<string, vector<vector<array<int, 3>>>> TM; unordered_map<string, vector<pair<int, int>>> SDM; { vector<string> A; for (int m = 1; m <= max(BL, SD); m++) words(m, A); vector<vector<vector<array<int, 3>>>> x(A.size()); vector<vector<pair<int, int>>> y(A.size());
#pragma omp parallel for schedule(dynamic)
    for (long i = (long)A.size() - 1; i >= 0; i--) { G h(A[i]); if (h.n <= BL) x[i] = trip0(A[i]); if (h.n <= SD) { set<pair<int, int>> o; if (h.n == 1) o.insert({0, 0}); else { S q(h); q.all = true; q.hit = [&](const V& p) { o.insert({p[0], p[h.L - 1]}); }; q.rec(0); } y[i].assign(o.begin(), o.end()); } }
    for (size_t i = 0; i < A.size(); i++) TM[A[i]] = move(x[i]), SDM[A[i]] = move(y[i]); } map<string, vector<vector<array<int, 3>>>> memo; map<string, vector<pair<int, int>>> seed; long tp = 0, tm = 0; map<int, array<long, 4>> byn;
#pragma omp parallel for schedule(dynamic) reduction(+:tp, tm, found, imp, exc)
  for (size_t wi = 0; wi < W.size(); wi++) { const string& w = W[wi]; int L = w.size(); G g(w); vector<array<int, 2>> pre(L + 1); pre[0] = {0, 0}; for (int i = 0; i < L; i++) { pre[i + 1] = pre[i]; pre[i + 1][i & 1]++; if (w[i] == '1') pre[i + 1][!(i & 1)]++; }
    auto sz = [&](int i, int j, int s) { return pre[j + 1][s] - pre[i][s]; }; auto nn = [&](int i, int j) { return sz(i, j, 0) + sz(i, j, 1); };
    vector<vector<B1>> P(L * L); 
    for (int len = 1; len <= L; len++) for (int i = 0; i + len <= L; i++) { int j = i + len - 1; auto& m = P[i * L + j]; int A = sz(i, j, i & 1), Z = sz(i, j, j & 1); m.assign(A, 0); if (nn(i, j) <= SD) { auto it = SDM.find(w.substr(i, len)); for (auto& e : it->second) m[e.first] |= one(e.second); continue; }
        for (int k = i; k < j; k++) { auto &X = P[i * L + k], &Y = P[(k + 1) * L + j]; int Xz = sz(i, k, k & 1), Yu = Y.size(), Xb = sz(i, k, j & 1), Ya = sz(k + 1, j, i & 1); for (size_t p = 0; p < X.size(); p++) if (X[p]) for (int d = 0; d < Yu; d++) { if (d < Xz && (X[p] >> (Xz - 1 - d) & 1)) m[p] |= Y[d] << Xb; if (d < Xz && (X[p] >> d & 1)) m[p + Ya] |= Y[Yu - 1 - d]; } } (void)Z; }
    if (getenv("ENDS")) { /* two-ends statement: first step on p = 0 or 1, last step on q; a = bare beginning */ auto& m = P[L - 1]; int bare = 0, tail = 0; while (bare < L && w[bare] == '0') bare++; while (tail < L && w[L - 1 - tail] == '0') tail++; int Q = g.f[(L - 1) & 1]; for (int p = 0; p < 2; p++) { int off = (p ? 0 : (bare + 1) / 2) + 5; string ms; int k = 0; for (int q = off; q < Q; q++) if (!(m[p] >> q & 1)) { k++; ms += " " + to_string(q); } tp += max(0, Q - off); tm += k;
#pragma omp critical
      if (k && show-- > 0) printf("%s n %d p %d a %d tail %d side %d missing q:%s\n", w.c_str(), g.n, p, bare, tail, Q, ms.c_str()); } continue; }
    vector<B1> pl(L, 0), sl(L, 0); /* places of last step of prefix ..i, of first step of suffix i.. */ for (int i = 0; i < L; i++) { for (B1 x : P[i]) pl[i] |= x; auto& m = P[i * L + L - 1]; for (size_t p = 0; p < m.size(); p++) if (m[p]) sl[i] |= one(p); }
    vector<B1> got(g.n, 0); vector<int> lf(L, -1); for (int k = L; k < g.n; k++) lf[g.ad[k][0]] = k;
    auto trip = [&](int i, int j) -> const vector<vector<array<int, 3>>>& { return TM.find(w.substr(i, j - i + 1))->second; };
    for (int st = 0; st < L; st++) for (int lea = 0; lea < 1 + (w[st] == '1'); lea++) { int v = lea ? lf[st] : st, vs = lea ? !(st & 1) : st & 1, F = g.f[vs]; B1 full = F == 128 ? ~(B1)0 : one(F) - 1;
      // right[j][place of step j] = places of v, for the stretch 0..j ; left likewise for i..L-1
      vector<vector<B1>> ri(L), le(L); for (int j = 0; j < L; j++) ri[j].assign(sz(0, j, j & 1), 0), le[j].assign(sz(j, L - 1, j & 1), 0);
      for (int i = max(0, st - 7); i <= st; i++) for (int j = st; j < min(L, st + 8); j++) { if (nn(i, j) > BL) break; auto& t = trip(i, j); int loc = lea ? (j - i + 1) + (int)count(w.begin() + i, w.begin() + st, '1') : st - i;
        int Be = sz(i, j, i & 1), Bf = sz(i, j, j & 1), Bv = sz(i, j, vs); for (auto& e : t[loc]) { int al = e[0], cc = e[1], be = e[2];
          if (i == 0) ri[j][be] |= one(cc); else { int zs = (i - 1) & 1, Z = sz(0, i - 1, zs), xf = sz(0, i - 1, j & 1), xv = sz(0, i - 1, vs); if (al < Z && (pl[i - 1] >> (Z - 1 - al) & 1)) ri[j][be + xf] |= one(cc + xv); int dd = Be - 1 - al; if (pl[i - 1] >> dd & 1) ri[j][be] |= one(cc); }
          // one long piece M = k..i-1 between the prefix and B (order M, B low to high or B, M), then the prefix; and the mirror image
          for (int k = i - 1; k > 0; k--) { auto& X = P[k * L + i - 1]; int Zm = sz(k, i - 1, (i - 1) & 1), Uk = sz(k, j, k & 1), zs = (k - 1) & 1, Zp = sz(0, k - 1, zs), xf = sz(0, k - 1, j & 1), xv = sz(0, k - 1, vs), mf = sz(k, i - 1, j & 1), mv = sz(k, i - 1, vs), ba = sz(i, j, k & 1);
            for (int o = 0; o < 2; o++) { int z = o ? Be - 1 - al : Zm - 1 - al; if (z < 0 || z >= Zm) continue; for (size_t p = 0; p < X.size(); p++) if (X[p] >> z & 1) { int A = o ? p + ba : p, C = o ? cc : cc + mv, D = o ? be : be + mf; if (A < Zp && (pl[k - 1] >> (Zp - 1 - A) & 1)) ri[j][D + xf] |= one(C + xv); if (pl[k - 1] >> (Uk - 1 - A) & 1) ri[j][D] |= one(C); } } }
          for (int k = j + 1; k < L - 1; k++) { auto& Y = P[(j + 1) * L + k]; int Um = Y.size(), Zk = sz(i, k, k & 1), U = sz(k + 1, L - 1, (k + 1) & 1), yi = sz(k + 1, L - 1, i & 1), yv = sz(k + 1, L - 1, vs), mi = sz(j + 1, k, i & 1), mv = sz(j + 1, k, vs), bk = sz(i, j, k & 1);
            for (int o = 0; o < 2; o++) { int u = o ? Um - 1 - be : Bf - 1 - be; if (u < 0 || u >= Um) continue; /* o = 0: B low */ for (B1 b = Y[u]; b; b &= b - 1) { int q = (uint64_t)b ? __builtin_ctzll((uint64_t)b) : 64 + __builtin_ctzll((uint64_t)(b >> 64)); int D = o ? q : q + bk, A = o ? al + mi : al, C = o ? cc + mv : cc; if (sl[k + 1] >> (Zk - 1 - D) & 1) le[i][A] |= one(C); if (D < U && (sl[k + 1] >> (U - 1 - D) & 1)) le[i][A + yi] |= one(C + yv); } } }
          if (j == L - 1) le[i][al] |= one(cc); else { int U = sz(j + 1, L - 1, (j + 1) & 1), yi = sz(j + 1, L - 1, i & 1), yv = sz(j + 1, L - 1, vs); int dd = Bf - 1 - be; if (sl[j + 1] >> dd & 1) le[i][al] |= one(cc); if (be < U && (sl[j + 1] >> (U - 1 - be) & 1)) le[i][al + yi] |= one(cc + yv); } } (void)Bv; }
      for (int j = st; j < L - 1; j++) for (int k = j + 1; k < L; k++) { auto& Y = P[(j + 1) * L + k]; int Z = ri[j].size(), U = Y.size(), xb = sz(0, j, k & 1), yv = sz(j + 1, k, vs); for (int d = 0; d < min(Z, U); d++) { B1 vv = ri[j][Z - 1 - d]; if (vv) for (B1 b = Y[d]; b; b &= b - 1) { int q = (uint64_t)b ? __builtin_ctzll((uint64_t)b) : 64 + __builtin_ctzll((uint64_t)(b >> 64)); ri[k][q + xb] |= vv; } vv = ri[j][d] << yv; if (vv) for (B1 b = Y[U - 1 - d]; b; b &= b - 1) { int q = (uint64_t)b ? __builtin_ctzll((uint64_t)b) : 64 + __builtin_ctzll((uint64_t)(b >> 64)); ri[k][q] |= vv; } } }
      for (int i = st; i > 0; i--) for (int k = i - 1; k >= 0; k--) { auto& X = P[k * L + i - 1]; int U = le[i].size(), Z = sz(k, i - 1, (i - 1) & 1), xv = sz(k, i - 1, vs), ya = sz(i, L - 1, k & 1); for (size_t p = 0; p < X.size(); p++) for (int d = 0; d < min(Z, U); d++) { if (X[p] >> (Z - 1 - d) & 1) le[k][p] |= le[i][d] << xv; if (X[p] >> d & 1) le[k][p + ya] |= le[i][U - 1 - d]; } }
      B1 r = 0; for (B1 x : ri[L - 1]) r |= x; for (B1 x : le[0]) r |= x; B1 rv = 0; for (int t = 0; t < F; t++) if (r >> t & 1) rv |= one(F - 1 - t); r |= rv; tp += F; int two = 0; for (auto& q : g.ad) two += q.size() == 2; long ms = 0; for (int t = 0; 2 * t < F; t++) if (!(r >> t & 1)) { if (two == 1 && g.ad[v].size() == 2 && (t & 1)) { exc++; continue; } if (two == g.n - 2 && g.n % 4 == 1 && g.ad[v].size() == 1 && t == (g.n - 1) / 4) { exc++; continue; } int res = -1; if (SL) { S q(g); for (int tr = 0; tr < 40 && res < 0; tr++) { q.reset(); q.r.seed(tr * 77 + 1); q.lim = tr < 30 ? SL / 50 + 500 : SL * (tr - 29); q.put(v, t); if (q.rec(0)) res = 1; else if (!q.cut) res = 0; } if (res == 1) { found++; continue; } if (!res) imp++; } ms++;
#pragma omp critical
        { if (show-- > 0) printf("%s %d %d 0 0 0 | %s n %d step %d%s place %d of %d\n", w.c_str(), v, t, res == 0 ? "IMPOSSIBLE" : SL ? "OPEN" : "", g.n, st, lea ? " leaf" : "", t, F); } } tm += ms; (void)full;
#pragma omp critical
      { auto& z = byn[g.n / 10 * 10]; z[0] += F; z[1] += ms; } }
  }
  if (SL) printf("found by search %ld, impossible %ld, ", found, imp); printf("known exceptions %ld\n", exc);
  printf("words %zu pairs (node, place) %ld, not built by joining (half the places) %ld\n", W.size(), tp, tm); for (auto& z : byn) printf("  %d.. nodes: pairs %ld not built %ld\n", z.first, z.second[0], z.second[1]); }
